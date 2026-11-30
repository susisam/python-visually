# Mixing not and and in one condition
raining = False
homework_done = True

if not raining and homework_done:
    print("Off to the park!")

# How Python works it out, one small step at a time:
#   not raining and homework_done
#   True        and True
#   True
