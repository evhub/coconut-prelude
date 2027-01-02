#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x740d4781

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Ersatz/Solver/CDCL.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Solver.CDCL: a SAT solver of the prelude's own, so that problems can be solved
without installing one.

It works as MiniSat does (conflict-driven clause learning): it guesses a
variable's value, follows what that implies, and when that ends in a
conflict, finds out which guesses were to blame, and learns a clause that rules them out
together. That takes milliseconds for puzzles, but programs written in C are a hundred
times faster, so use one of those (see Ersatz.Solver) for problems with more than some ten
thousands of clauses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from heapq import heapify  #14 (line in Coconut source)
from heapq import heappop  #14 (line in Coconut source)
from heapq import heappush  #14 (line in Coconut source)

from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.Ersatz.Problem import SAT  #17 (line in Coconut source)
from prelude.Ersatz.Solution import Result  #18 (line in Coconut source)
from prelude.Ersatz.Solution import Satisfied  #18 (line in Coconut source)
from prelude.Ersatz.Solution import Solver  #18 (line in Coconut source)
from prelude.Ersatz.Solution import Unsatisfied  #18 (line in Coconut source)


#: a clause, whose first two literals are the ones that are watched
if TYPE_CHECKING:  #22 (line in Coconut source)
    _Clause = _coconut.TypeAliasType("_Clause", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Clause = _coconut_type_alias('_Clause', 'T.List[int]', _coconut.globals())  #22 (line in Coconut source)



class Search():  #25 (line in Coconut source)
    """
    The state of a search, which Data.SBV's solver goes on from. What's indexed by literal is a list that has twice as many
    places as there are variables, so that a negative literal counts from its end.
    """  #29 (line in Coconut source)

    __slots__ = (  #31 (line in Coconut source)
        "size",  #32 (line in Coconut source)
        "values",  #33 (line in Coconut source)
        "watches",  #34 (line in Coconut source)
        "levels",  #35 (line in Coconut source)
        "reasons",  #36 (line in Coconut source)
        "trail",  #37 (line in Coconut source)
        "starts",  #38 (line in Coconut source)
        "head",  #39 (line in Coconut source)
        "conflict",  #40 (line in Coconut source)
        "activity",  #41 (line in Coconut source)
        "increment",  #42 (line in Coconut source)
        "order",  #43 (line in Coconut source)
        "phase",  #44 (line in Coconut source)
        "learned",  #45 (line in Coconut source)
        "limit",  #46 (line in Coconut source)
        "conflicts",  #47 (line in Coconut source)
        "restarts",  #48 (line in Coconut source)
        "until",  #49 (line in Coconut source)
        "result")  #50 (line in Coconut source)

    def __init__(self, size: int, clauses: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> None:  #53 (line in Coconut source)
        self.size = size  # NOQA (initialization)  #54 (line in Coconut source)
        #: whether each literal is true, or None
        self.values: T.List[_coconut.typing.Optional[bool]] = [None,] * (2 * size + 1)  # NOQA (initialization)  #56 (line in Coconut source)
        #: the clauses that watch each literal, to look at when it becomes false
        self.watches: T.List[T.List[_Clause]] = [[] for _ in range(2 * size + 1)]  # NOQA (initialization)  #58 (line in Coconut source)
        #: how many guesses there were when each variable got its value, and the clause that implied it
        self.levels: T.List[int] = [0,] * (size + 1)  # NOQA (initialization)  #62 (line in Coconut source)
        self.reasons: T.List[_coconut.typing.Optional[_Clause]] = [None,] * (size + 1)  # NOQA (initialization)  #63 (line in Coconut source)
        #: the literals that are true, in order, and where in it each guess is
        self.trail: T.List[int] = []  # NOQA (initialization)  #65 (line in Coconut source)
        self.starts: T.List[int] = []  # NOQA (initialization)  #66 (line in Coconut source)
        #: how many of the trail's literals have been followed, and the clause that turned out false
        self.head = 0  # NOQA (initialization)  #68 (line in Coconut source)
        self.conflict: _coconut.typing.Optional[_Clause] = None  # NOQA (initialization)  #69 (line in Coconut source)
        #: how often each variable has been in conflicts lately, and a heap of the most active
        self.activity: T.List[float] = [0.0,] * (size + 1)  # NOQA (initialization)  #71 (line in Coconut source)
        self.increment = 1.0  # NOQA (initialization)  #72 (line in Coconut source)
        self.order: T.List[(_coconut.typing.Tuple[float, int])] = [(0.0, atom) for atom in range(1, size + 1)]  # NOQA (initialization)  #73 (line in Coconut source)
        #: the last value of each variable, which is guessed again
        self.phase: T.List[bool] = [False,] * (size + 1)  # NOQA (initialization)  #77 (line in Coconut source)
        #: the clauses that were learned, and how many of them to keep
        self.learned: T.List[_Clause] = []  # NOQA (initialization)  #79 (line in Coconut source)
        self.limit = 2000  # NOQA (initialization)  #80 (line in Coconut source)
        self.conflicts = 0  # NOQA (initialization)  #81 (line in Coconut source)
        self.restarts = 0  # NOQA (initialization)  #82 (line in Coconut source)
        self.until = 100  # NOQA (initialization)  #83 (line in Coconut source)
        self.result: _coconut.typing.Optional[bool] = None  # NOQA (initialization)  #84 (line in Coconut source)
        consume(map(self.add, clauses))  #85 (line in Coconut source)


    def add(self, literals: _coconut.typing.Iterable[int]) -> None:  #87 (line in Coconut source)
        """Add a clause of the problem, before the search starts."""  #88 (line in Coconut source)
        clause = sorted(set(literals), key=abs)  #89 (line in Coconut source)
        if any((-literal in clause for literal in clause)):  #90 (line in Coconut source)
            return  #91 (line in Coconut source)
        if len(clause) >= 2:  #92 (line in Coconut source)
            self.watch(clause)  #93 (line in Coconut source)
        elif not clause or self.values[clause[0]] is False:  #94 (line in Coconut source)
            self.result = False  # NOQA (a search is mutable)  #95 (line in Coconut source)
        elif self.values[clause[0]] is None:  #96 (line in Coconut source)
            self.assign(clause[0], None)  #97 (line in Coconut source)


    def grow(self, more: int) -> None:  #99 (line in Coconut source)
        """Make room for more variables."""  #100 (line in Coconut source)
        size = self.size  #101 (line in Coconut source)
        # (a literal's place counts from the start or from the end, so what's new goes between)
        self.values[size + 1:size + 1] = [None,] * (2 * more)  # NOQA (the solver's state)  #103 (line in Coconut source)
        self.watches[size + 1:size + 1] = [[] for _ in range(2 * more)]  # NOQA (the solver's state)  #104 (line in Coconut source)
        self.levels.extend([0,] * more)  # NOQA (the solver's state)  #107 (line in Coconut source)
        self.reasons.extend([None,] * more)  # NOQA (the solver's state)  #108 (line in Coconut source)
        self.activity.extend([0.0,] * more)  # NOQA (the solver's state)  #109 (line in Coconut source)
        self.phase.extend([False,] * more)  # NOQA (the solver's state)  #110 (line in Coconut source)
        consume((heappush(self.order, (0.0, size + 1 + i)) for i in range(more)))  #111 (line in Coconut source)
        self.size += more  # NOQA (the solver's state)  #112 (line in Coconut source)


    def watch(self, clause: _Clause) -> None:  #114 (line in Coconut source)
        self.watches[clause[0]].append(clause)  # NOQA (the solver's state)  #115 (line in Coconut source)
        self.watches[clause[1]].append(clause)  # NOQA (the solver's state)  #116 (line in Coconut source)


    def assign(self, literal: int, reason: _coconut.typing.Optional[_Clause]) -> None:  #118 (line in Coconut source)
        self.values[literal] = True  # NOQA (a search is mutable)  #119 (line in Coconut source)
        self.values[-literal] = False  # NOQA (a search is mutable)  #120 (line in Coconut source)
        self.levels[abs(literal)] = len(self.starts)  # NOQA (a search is mutable)  #121 (line in Coconut source)
        self.reasons[abs(literal)] = reason  # NOQA (a search is mutable)  #122 (line in Coconut source)
        self.trail.append(literal)  # NOQA (the solver's state)  #123 (line in Coconut source)


    def propagate(self) -> None:  #125 (line in Coconut source)
        """Follow what the newest literals imply, until there's nothing more or a conflict."""  #126 (line in Coconut source)
        while self.conflict is None and self.head < len(self.trail):  #127 (line in Coconut source)
            self.falsify(-self.trail[self.head])  #128 (line in Coconut source)
            self.head += 1  # NOQA (a search is mutable)  #129 (line in Coconut source)


    def falsify(self, literal: int) -> None:  #131 (line in Coconut source)
        self.watches[literal] = [clause for clause in self.watches[literal] if self.keeps(clause, literal)]  # NOQA (a search is mutable)  #132 (line in Coconut source)


    def keeps(self, clause: _Clause, literal: int) -> bool:  #136 (line in Coconut source)
        """
        Whether a clause goes on watching a literal that has become false,
        rather than another one of its literals.
        """  #140 (line in Coconut source)
        if self.conflict is not None:  #141 (line in Coconut source)
            return True  #142 (line in Coconut source)
        if clause[0] == literal:  #143 (line in Coconut source)
            clause[0], clause[1] = clause[1], literal  # NOQA (a search is mutable)  #144 (line in Coconut source)
        if self.values[clause[0]]:  #145 (line in Coconut source)
            return True  #146 (line in Coconut source)
        found = next(  #147 (line in Coconut source)
            (n for n in range(2, len(clause)) if self.values[clause[n]] is not False), 0)  #148 (line in Coconut source)
        if found:  #150 (line in Coconut source)
            clause[1], clause[found] = clause[found], literal  # NOQA (a search is mutable)  #151 (line in Coconut source)
            self.watches[clause[1]].append(clause)  # NOQA (the solver's state)  #152 (line in Coconut source)
            return False  #153 (line in Coconut source)
        if self.values[clause[0]] is None:  #154 (line in Coconut source)
            self.assign(clause[0], clause)  #155 (line in Coconut source)
        else:  #156 (line in Coconut source)
            self.conflict = clause  # NOQA (a search is mutable)  #157 (line in Coconut source)
        return True  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def blamed(  #160 (line in Coconut source)
        self,  #161 (line in Coconut source)
        position: int,  #162 (line in Coconut source)
        here: T.FrozenSet[int],  #163 (line in Coconut source)
        earlier: T.FrozenSet[int]) -> (  #164 (line in Coconut source)
        _coconut.typing.Tuple[int, T.FrozenSet[int]]):  #165 (line in Coconut source)
        """
        Go back over the literals that led to a conflict (here has the
        variables of the last guess's level, and earlier the false literals
        from before it), up to the first one that all of it went through.
        """  #170 (line in Coconut source)
        while True:  #160 (line in Coconut source)
            literal = self.trail[position]  #171 (line in Coconut source)
            atom = abs(literal)  #172 (line in Coconut source)
            if atom not in here:  #173 (line in Coconut source)
                _coconut_tre_method_0 = self.blamed  #174 (line in Coconut source)
                try:  #174 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #174 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #174 (line in Coconut source)
                    _coconut_tre_check_0 = False  #174 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                    (position, here, earlier,) = (position - 1, here, earlier,)  #174 (line in Coconut source)
                    continue  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(position - 1, here, earlier)  #174 (line in Coconut source)

            if len(here) == 1:  #175 (line in Coconut source)
                return (literal, earlier)  #176 (line in Coconut source)
            now, before = self.split(([] if (__coconut_none_coalesce_0__ := self.reasons[atom]) is None else __coconut_none_coalesce_0__))  #177 (line in Coconut source)
            _coconut_tre_method_0 = self.blamed  #178 (line in Coconut source)
            try:  #178 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #178 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #178 (line in Coconut source)
                _coconut_tre_check_0 = False  #178 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #178 (line in Coconut source)
                (position, here, earlier,) = (position - 1, (here | now) - {atom}, earlier | before,)  #178 (line in Coconut source)
                continue  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(position - 1, (here | now) - {atom}, earlier | before)  #178 (line in Coconut source)
            return None  #160 (line in Coconut source)

    if not TYPE_CHECKING:  #160 (line in Coconut source)
        global _coconut_recursive_func_0  #160 (line in Coconut source)
        _coconut_recursive_func_0 = blamed  #160 (line in Coconut source)


    def split(self, clause: _Clause) -> (_coconut.typing.Tuple[T.FrozenSet[int], T.FrozenSet[int]]):  #180 (line in Coconut source)
        """The variables of a clause that are of the last guess's level, and its earlier literals."""  #181 (line in Coconut source)
        consume(map(self.bump, clause))  #182 (line in Coconut source)
        level = len(self.starts)  #183 (line in Coconut source)
        return (  #184 (line in Coconut source)
            frozenset((abs(x) for x in clause if self.levels[abs(x)] == level)),  #185 (line in Coconut source)
            frozenset((x for x in clause if 0 < self.levels[abs(x)] < level)))  #186 (line in Coconut source)


    def bump(self, literal: int) -> None:  #189 (line in Coconut source)
        self.activity[abs(literal)] += self.increment  # NOQA (a search is mutable)  #190 (line in Coconut source)


    def learn(self, clause: _Clause) -> None:  #192 (line in Coconut source)
        """Find out why there's a conflict, and go back to where that would have been noticed."""  #193 (line in Coconut source)
        self.conflict = None  # NOQA (a search is mutable)  #194 (line in Coconut source)
        self.conflicts += 1  # NOQA (a search is mutable)  #195 (line in Coconut source)
        now, before = self.split(clause)  #196 (line in Coconut source)
        literal, blamed = self.blamed(len(self.trail) - 1, now, before)  #197 (line in Coconut source)
        # (a literal that the others already imply isn't needed)
        needed = sorted(  #199 (line in Coconut source)
            (x for x in blamed if not self.implied(x, blamed)),  #200 (line in Coconut source)
            key=(lambda x: self.levels[abs(x)]),  #201 (line in Coconut source)
            reverse=True)  #202 (line in Coconut source)
        new = [-literal, *needed]  #204 (line in Coconut source)
        self.backtrack(self.levels[abs(new[1])] if needed else 0)  #205 (line in Coconut source)
        if needed:  #206 (line in Coconut source)
            self.watch(new)  #207 (line in Coconut source)
            self.learned.append(new)  # NOQA (the solver's state)  #208 (line in Coconut source)
        self.assign(-literal, new if needed else None)  #209 (line in Coconut source)
        self.decay()  #210 (line in Coconut source)


    def implied(self, literal: int, others: T.FrozenSet[int]) -> bool:  #212 (line in Coconut source)
        reason = self.reasons[abs(literal)]  #213 (line in Coconut source)
        return reason is not None and all(  #214 (line in Coconut source)
            (x == -literal or x in others or self.levels[abs(x)] == 0 for x in reason))  #215 (line in Coconut source)


    def decay(self) -> None:  #218 (line in Coconut source)
        """Make the conflicts so far size less than the ones to come."""  #219 (line in Coconut source)
        self.increment *= 1.05  # NOQA (a search is mutable)  #220 (line in Coconut source)
        if self.increment > 1e100:  #221 (line in Coconut source)
            self.increment *= 1e-100  # NOQA (a search is mutable)  #222 (line in Coconut source)
            self.activity = [x * 1e-100 for x in self.activity]  # NOQA (a search is mutable)  #223 (line in Coconut source)
            self.reorder()  #224 (line in Coconut source)


    def reorder(self) -> None:  #226 (line in Coconut source)
        self.order = [(-self.activity[atom], atom) for atom in range(1, self.size + 1)]  # NOQA (a search is mutable)  #227 (line in Coconut source)
        heapify(self.order)  #230 (line in Coconut source)


    def backtrack(self, level: int) -> None:  #232 (line in Coconut source)
        """Take back the guesses after the first few, and what came of them."""  #233 (line in Coconut source)
        if level < len(self.starts):  #234 (line in Coconut source)
            undone = self.trail[self.starts[level]:]  #235 (line in Coconut source)
            del self.trail[self.starts[level]:]  # NOQA (a search is mutable)  #236 (line in Coconut source)
            del self.starts[level:]  # NOQA (a search is mutable)  #237 (line in Coconut source)
            self.head = len(self.trail)  # NOQA (a search is mutable)  #238 (line in Coconut source)
            consume(map(self.undo, undone))  #239 (line in Coconut source)


    def undo(self, literal: int) -> None:  #241 (line in Coconut source)
        atom = abs(literal)  #242 (line in Coconut source)
        self.phase[atom] = literal > 0  # NOQA (a search is mutable)  #243 (line in Coconut source)
        self.values[literal] = None  # NOQA (a search is mutable)  #244 (line in Coconut source)
        self.values[-literal] = None  # NOQA (a search is mutable)  #245 (line in Coconut source)
        self.reasons[atom] = None  # NOQA (a search is mutable)  #246 (line in Coconut source)
        heappush(self.order, (-self.activity[atom], atom))  #247 (line in Coconut source)


    def restart(self) -> None:  #249 (line in Coconut source)
        """Start guessing again, with what has been learned."""  #250 (line in Coconut source)
        self.restarts += 1  # NOQA (a search is mutable)  #251 (line in Coconut source)
        self.until = self.conflicts + 100 * _luby(self.restarts)  # NOQA (a search is mutable)  #252 (line in Coconut source)
        self.backtrack(0)  #253 (line in Coconut source)
        self.reorder()  #254 (line in Coconut source)
        if len(self.learned) > self.limit:  #255 (line in Coconut source)
            self.forget()  #256 (line in Coconut source)


    def forget(self) -> None:  #258 (line in Coconut source)
        """Forget the longer half of the learned clauses."""  #259 (line in Coconut source)
        kept = (list)(_coconut_iter_getitem(sorted(self.learned, key=len), _coconut.slice(None, len(self.learned) // 2)))  #260 (line in Coconut source)
        gone = {id(clause) for clause in self.learned} - {id(clause) for clause in kept}  #261 (line in Coconut source)
        self.watches = [[clause for clause in clauses if id(clause) not in gone] for clauses in self.watches]  # NOQA (a search is mutable)  #262 (line in Coconut source)
        self.learned = kept  # NOQA (a search is mutable)  #266 (line in Coconut source)
        self.limit += 500  # NOQA (a search is mutable)  #267 (line in Coconut source)


    def guess(self) -> None:  #269 (line in Coconut source)
        """Give the most active variable that has no value its last one."""  #270 (line in Coconut source)
        atom = heappop(self.order)[1]  #271 (line in Coconut source)
        if self.values[atom] is None:  #272 (line in Coconut source)
            self.starts.append(len(self.trail))  # NOQA (the solver's state)  #273 (line in Coconut source)
            self.assign(atom if self.phase[atom] else -atom, None)  #274 (line in Coconut source)


    def step(self) -> None:  #276 (line in Coconut source)
        self.propagate()  #277 (line in Coconut source)
        if self.conflict is not None:  #278 (line in Coconut source)
            if self.starts:  #279 (line in Coconut source)
                self.learn(self.conflict)  #280 (line in Coconut source)
            else:  #281 (line in Coconut source)
                self.result = False  # NOQA (a search is mutable)  #282 (line in Coconut source)
        elif len(self.trail) == self.size:  #283 (line in Coconut source)
            self.result = True  # NOQA (a search is mutable)  #284 (line in Coconut source)
        elif self.conflicts >= self.until:  #285 (line in Coconut source)
            self.restart()  #286 (line in Coconut source)
        else:  #287 (line in Coconut source)
            self.guess()  #288 (line in Coconut source)


    def run(self) -> bool:  #290 (line in Coconut source)
        while self.result is None:  #291 (line in Coconut source)
            self.step()  #292 (line in Coconut source)
        return bool(self.result)  #293 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #293 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def _luby(n: int) -> int:  #296 (line in Coconut source)
    """The nth of 1, 1, 2, 1, 1, 2, 4, 1, …, which is how long to go on before each restart."""  #297 (line in Coconut source)
    while True:  #296 (line in Coconut source)
        if n & (n + 1) == 0:  #298 (line in Coconut source)
            return (n + 1) // 2  #298 (line in Coconut source)
        try:  #298 (line in Coconut source)
            _coconut_tre_check_0 = _luby is _coconut_recursive_func_1  #298 (line in Coconut source)
        except _coconut.NameError:  #298 (line in Coconut source)
            _coconut_tre_check_0 = False  #298 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #298 (line in Coconut source)
            (n,) = (n - (1 << (n + 1).bit_length() - 1) + 1,)  #298 (line in Coconut source)
            continue  #298 (line in Coconut source)
        else:  #298 (line in Coconut source)
            return _coconut_tail_call_of(_luby)(n - (1 << (n + 1).bit_length() - 1) + 1)  #298 (line in Coconut source)
        return None  #296 (line in Coconut source)


_coconut_recursive_func_1 = _luby  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_luby)  #296 (line in Coconut source)


def solveClauses(  #301 (line in Coconut source)
    size: int,  #302 (line in Coconut source)
    clauses: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> _coconut.typing.Optional[T.Dict[int, bool]]:  #303 (line in Coconut source)
    """
    Values for the variables from 1 to size, of which each clause has a literal that's true
    (a number, or the negative one for a variable that's false), or None if there aren't any:

        from prelude.Ersatz.Solver.CDCL import solveClauses
        solveClauses(2, [[1, 2], [-1]])  # {1: False, 2: True}
    """  #311 (line in Coconut source)
    _coconut_where_search_0 = Search(size, clauses)  #317 (line in Coconut source)


    return (  #312 (line in Coconut source)
        {atom: bool(_coconut_where_search_0.values[atom]) for atom in range(1, size + 1)}  #313 (line in Coconut source)
        if _coconut_where_search_0.run()  #314 (line in Coconut source)
        else None)  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveClauses)  #301 (line in Coconut source)


def _solve(problem: T.Any) -> (_coconut.typing.Tuple[Result, T.Mapping[int, bool]]):  #320 (line in Coconut source)
    values = solveClauses(  #321 (line in Coconut source)
        problem.__dimacsNumVariables__(), problem.__dimacsClauses__())  #322 (line in Coconut source)
    return (Unsatisfied(), {}) if values is None else (Satisfied(), values)  #324 (line in Coconut source)


#: cdcl :: MonadIO m => Solver SAT m
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve)  #320 (line in Coconut source)


cdcl: Solver = Solver(SAT(), lambda problem: IO(lambda: _solve(problem)))  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)


__all__ = ["Search", "cdcl", "solveClauses"]  #331 (line in Coconut source)
