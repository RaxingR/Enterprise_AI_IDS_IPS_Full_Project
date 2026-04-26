#include <stdio.h> 
threat_scores = {}

def update_threat_score(ip):
    if ip not in threat_scores:
        threat_scores[ip] = 0

    threat_scores[ip] += 1
    return threat_scores[ip]
