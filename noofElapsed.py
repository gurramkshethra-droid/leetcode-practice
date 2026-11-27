class Solution(object):
    def secondsBetweenTimes(self, startTime, endTime):
        """
        :type startTime: str
        :type endTime: str
        :rtype: int
        """
        k=list(startTime.split(':'))
        l=list(endTime.split(':'))
        hour=int(l[0])-int(k[0])
        minutes=int(l[1])-int(k[1])
        sec=int(l[2])-int(k[2])
        total=0
        total=hour*60*60+minutes*60+sec
        if total<0:
            total+=24*3600
        return total
