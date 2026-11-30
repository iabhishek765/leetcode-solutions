-- Problem: Actors and Directors Who Cooperated At Least Three Times (LC #1050)
-- Difficulty: Easy
-- Link: https://leetcode.com/problems/actors-and-directors-who-cooperated-at-least-three-times/
--
-- Approach:
-- GROUP BY the (actor_id, director_id) pair
-- HAVING COUNT(*) >= 3 keeps pairs that worked together 3+ times
-- Time: O(n) | Space: O(n)
--
-- ML Connection:
-- Counting co-occurrences of pairs is the basis of
-- recommendation systems and graph edge-weight features.

SELECT actor_id, director_id
FROM ActorDirector
GROUP BY actor_id, director_id
HAVING COUNT(*) >= 3;
