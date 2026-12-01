// Experiment 25: Ad Hoc Routing: Proactive (DSDV) versus Reactive (AODV)
// Course: ITA03 - Mobile Computing LAB | Author: K. Showkath Ali (192324224)
package mobilecomputing.lab25;

import inet.networklayer.configurator.ipv4.Ipv4NetworkConfigurator;
import inet.node.aodv.AodvRouter;
import inet.node.dsdv.DsdvRouter;
import inet.physicallayer.wireless.ieee80211.packetlevel.Ieee80211ScalarRadioMedium;

network ManetRoutingComparison
{
    parameters:
        int numNodes = default(25);
        @display("bgb=1000,1000");
    submodules:
        configurator: Ipv4NetworkConfigurator {
            @display("p=60,60");
        }
        radioMedium: Ieee80211ScalarRadioMedium {
            @display("p=60,130");
        }
        node[numNodes]: <default("AodvRouter")> like inet.node.contract.INetworkNode {
            @display("i=device/pocketpc_s");
        }
}
