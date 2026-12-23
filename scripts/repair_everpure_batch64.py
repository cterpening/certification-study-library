"""Align Everpure objective maps and replace repeated generic cases."""
from pathlib import Path
import re
R=Path(__file__).resolve().parents[1]
cases={
'FBSS':[
('A field engineer reports a blade fault and rising temperature. Compare component and environmental alerts, system topology, recent changes and physical connectivity. Identify the supported diagnostic evidence and escalation owner before any replacement.','Failure mode: replacing a component based only on a single alert can miss a cooling or fabric issue.'),
('An upgrade precheck reports a blocked prerequisite. Record the target version, current state, failed check and approved upgrade path. Resolve the precondition and verify health after the change using supported evidence.','Failure mode: treating a completed transfer as proof that the cluster is healthy.'),
('An NFS user sees permission denied while SMB access succeeds. Trace NFS identity mapping, export rules, directory permissions, mount options and client version separately. Compare the effective identity and a known-good request.','Failure mode: changing broad permissions before establishing which policy layer denied access.'),
('A multi-chassis system reports uneven client throughput. Check LAG membership, VLAN/subnet reachability, interface counters and both endpoint paths. Correlate the client trace with system logs before changing topology.','Failure mode: interpreting a successful ping as proof of storage protocol health.'),
('A team must recover a deleted file after a security incident. Confirm the protected snapshot, retention and SafeMode state, authorized recovery path and target before changing protection. Record who approves the operation and validate recovered data.','Failure mode: assuming a configured snapshot policy proves that the required recovery point exists.'),
('Throughput has fallen while latency and client concurrency rise. Compare the current workload to a baseline, then inspect network, protocol and system signals. Change one scoped factor and measure the same workload again.','Failure mode: adding client parallelism without checking server, network or workload limits.')],
'MGS':[
('A block migration shows intermittent path loss. Compare source host multipath state, fabric zoning, target mapping and event timestamps; validate a small representative I/O path before a full wave.','Failure mode: retrying transfers without fixing a path or host configuration defect.'),
('Files arrive but users cannot open them. Compare source and target identity models, ACLs, directory structure and protocol behavior. Test representative users and permissions, not only file counts.','Failure mode: assuming byte-level copy proves usable access semantics.'),
('A copied object is missing at the target. Check account/key scope, bucket policy, versioning and replication state; compare object identifiers and logs for a small sample.','Failure mode: rotating credentials before determining whether the issue is authorization, version state or replication.'),
('A migration window is delayed by SAN congestion. Inspect fabric health, path redundancy and competing workloads with fabric and host owners; revise the wave or schedule only after confirming the recovery window.','Failure mode: treating IP reachability as evidence that Fibre Channel paths are healthy.'),
('A customer plans 4,000 workloads with an uncertain dependency map. Discover hosts, applications, data size/change rate and owners, then pilot one representative group. Use pilot evidence to revise wave criteria and rollback readiness.','Failure mode: scheduling by volume alone while overlooking shared identity or application dependencies.')],
'PAE':[
('A customer reports slow analytics, but has no workload profile. Establish I/O pattern, latency target, growth, protection goal and operating constraints. Separate measured facts from estimates and identify what sizing or assessment evidence is still missing.','Failure mode: proposing a platform before understanding workload and service requirements.'),
('A design must serve block database traffic and shared unstructured files across two sites. Compare product fit, host/network paths, failure domains, recovery objectives and operating ownership. Explain why each placement meets the workload rather than listing product features.','Failure mode: claiming availability without validating the end-to-end host, fabric and replication design.'),
('The selected design uses synchronous replication for one workload and asynchronous replication for another. Validate host personality, protocol, connectivity, configuration consistency and recovery evidence for each; confirm third-party integration support and version compatibility.','Failure mode: using a product capability statement as proof that a specific integration is supported.')],
'PEP':[
('A team is planning an air-gapped cluster. Validate platform and Kubernetes version, private image/chart mirror, nodes, CPU/memory, devices, network, topology labels and quorum plan before applying the installation spec. After install, inspect StorageNode and cluster status.','Failure mode: declaring success because operator pods exist while the storage cluster has not reached healthy quorum.'),
('A workload needs persistent volumes shared by several pods. Compare access mode, StorageClass, replication and reclaim behavior to the app’s concurrency and recovery needs. Test a PVC lifecycle and document what happens after deletion.','Failure mode: assuming a bound claim proves correct data sharing or safe reclamation.'),
('A cluster has encrypted volumes and a planned node change. Confirm key/secret ownership, PX-Security state, maintenance impact and recovery path. For DR, verify ClusterPair state and choose asynchronous or Metro based on latency and data-loss objectives.','Failure mode: rotating a cluster-wide key or initiating failover without checking existing volume and application implications.'),
('A stateful application is slow and a pool approaches capacity. Correlate Kubernetes events, Portworx status, volume placement, node/pool capacity and Prometheus trends. Collect logs and identify whether the bottleneck is a device, network, quorum, placement or application.','Failure mode: restarting a component based on one dashboard signal without preserving diagnostic evidence.')]
}
codes={'FBSS':'FBSS','MGS':'MGS','PAE':'PAE','PEP':'PEP'}
for code,examples in cases.items():
 p=next((R/'guides').glob(f'{code}-everpure-certified-*.md')); s=p.read_text(encoding='utf8')
 for i,(scenario,failure) in enumerate(examples,1):
  pattern=r'\*\*Original scenario:\*\* A team is planning or troubleshooting work in this domain\. Identify the observed evidence, assumptions, operational risk, decision owner and a safe next check\. Explain what would change your recommendation\.\n\n\*\*Self-check:\*\* State one common failure mode, one source or version fact to verify, and what evidence would demonstrate success\. This is a conceptual exercise; no product procedure was executed\.'
  repl=f'**Worked scenario:** {scenario}\n\n**Failure mode:** {failure.split(": ",1)[1]}\n\n**Self-check:** Name the evidence that would show the issue is resolved, the responsible owner and one current product-version detail to verify. This is a conceptual exercise; no product procedure was executed.'
  s,n=re.subn(pattern,repl,s,count=1)
  if n!=1: raise SystemExit(f'Could not replace scenario {code} {i}')
 weights={'FBSS':['15%','20%','25%','15%','20%','10%'],'MGS':['33%','23%','15%','13%','15%'],'PAE':['37%','45%','18%'],'PEP':['27%','17%','43%','13%']}[code]
 rows=re.findall(r'(?m)^\| \[([^\]]+)\]\(#domain-(\d+)\) \| [^|]+ \| ([^|]+) \|$',s)
 for title,num,summary in rows:
  idx=int(num)-1
  if idx<len(weights):
   s=s.replace(f'| [{title}](#domain-{num}) | Not captured | {summary} |',f'| [{title}](#domain-{num}) | {weights[idx]} | {summary} |')
 p.write_text(s,encoding='utf8')
print('Aligned published weights and added domain-specific cases for 18 topics.')
