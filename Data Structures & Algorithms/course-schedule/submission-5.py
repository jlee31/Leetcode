class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        worryfree = set()

        adlist = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adlist[course].append(prereq)

        def dfs(course):

            if course in worryfree:
                return True

            if course in visited:
                return False
            else:
                visited.add(course)
            
            
            
            for prereq in adlist[course]:
                ret = dfs(prereq)
                if ret == False:
                    return False
            visited.remove(course)
            worryfree.add(course)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
            # worryfree.add(course)

        return True

