#
# Send a reset datagram to a node, specifically the LCC-LocoNet Gateway node "Bend GW"
#
# Bob Jacobsen  2026

import jmri
import org.openlcb

# specify user name of node to reset
nodeName = "Bend GW"

class LocalMemo (org.openlcb.implementations.DatagramService.DatagramServiceTransmitMemo) :
    # needed because DSTM is an abstract class
    def handleSuccess(self, flags) :
        return
    def handleFailure(self, flags) :
        return

systemMemo = jmri.InstanceManager.getDefault(jmri.jmrix.can.CanSystemConnectionMemo)
olcbConfigMgr = jmri.InstanceManager.getDefault().getInstance(jmri.jmrix.openlcb.OlcbConfigurationManager)
store = olcbConfigMgr.get(org.openlcb.MimicNodeStore)

# obtain the node ID of the named node
for node in store.getNodeMemos() :
    snip = node.getSimpleNodeIdent()
    if (snip != None) :
        if snip.getUserName() == nodeName :
            # send the reset
            memo = LocalMemo(node.getNodeID(),[0x20, 0xA9])
            service = systemMemo.get(org.openlcb.implementations.DatagramService)
            service.sendData(memo)
            break
