class AliasDict(dict):
    def __init__(self, *args, **kwargs):
        super(AliasDict, self).__init__(*args, **kwargs)
        self.aliases = {}

    def alias(self, from_, to):
        self.aliases[from_] = to


    def aliases_of(self, name):
        """
        Returns other names for given real key or alias ``name``.

        If given a real key, returns its aliases.

        If given an alias, returns the real key it points to, plus any other
        aliases of that real key. (The given alias itself is not included in
        the return value.)
        """
        names = []
        key = name
        # self.aliases keys are aliases, not realkeys. Easy test to see if we
        # should flip around to the POV of a realkey when given an alias.
        if name in self.aliases:
            key = self.aliases[name]
            # Ensure the real key shows up in output.
            names.append(key)
        # 'key' is now a realkey, whose aliases are all keys whose value is
        # itself. Filter out the original name given.
        names.extend(
            [k for k, v in self.aliases.items() if v == key and k != name]
        )
        return names


    def __setitem__(self, key, value):


        return self._handle(key, value, single, None, unaliased)

    def __getitem__(self, key):



        return self._handle(key, None, single, multi, unaliased)

    def __contains__(self, key):



        return self._handle(key, None, single, multi, unaliased)

    def __delitem__(self, key):


        return self._handle(key, None, single, None, unaliased)
