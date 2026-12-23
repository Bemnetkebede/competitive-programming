class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)
        for pre , course in prerequisites:
            graph[pre].append(course)
        white, grey, black = 0, 1, 2
        state = [white] * numCourses
        def dfs(node):
            state[node] =  grey
            
            for nei in graph[node]:
                if state[nei] == grey:
                    return False
                if state[nei] == white:
                    if not dfs(nei):
                        return False
            state[node] = black
            return True
        for course in range(numCourses):
            if state[course] == white:
                if not dfs(course):
                    return False
        return True
        