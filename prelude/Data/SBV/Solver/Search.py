#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fb4b75a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Solver/Search.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Solver.Search: a search for values that make clauses true, as in Ersatz's solver, where
some of the literals are also bounds of numbers, which Simplex keeps an eye on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.SBV.Solver.Simplex import Conflict  #8 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Linear  #8 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import near  #8 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Near  #8 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Simplex  #8 (line in Coconut source)
from prelude.Ersatz.Solver.CDCL import Search  #9 (line in Coconut source)


class Undecided(Exception):  #12 (line in Coconut source)
    """That a problem can't be decided, with the reason."""  #13 (line in Coconut source)


class Arithmetic(Search):  #16 (line in Coconut source)
    """
    A search that new clauses and variables can be added to after it's done, and that can be
    asked about assumptions. Its first variable is always true.
    """  #20 (line in Coconut source)

    def __init__(self) -> None:  #22 (line in Coconut source)
        super().__init__(1, [[1,],])  #23 (line in Coconut source)
        self.numbers = Simplex()  # NOQA (initialization)  #24 (line in Coconut source)
        #: whether each of Simplex's variables is a whole number
        self.whole: T.List[bool] = []  # NOQA (initialization)  #26 (line in Coconut source)
        #: the variables that mean that a number is at most so much
        self.meanings: T.Dict[int, (_coconut.typing.Tuple[int, Near])] = {}  # NOQA (initialization)  #28 (line in Coconut source)
        self.bounds: T.Dict[int, T.Dict[Near, int]] = {}  # NOQA (initialization)  #29 (line in Coconut source)
        #: how many of the trail's literals Simplex knows, and its changes before each
        self.told = 0  # NOQA (initialization)  #31 (line in Coconut source)
        self.marks: T.List[int] = []  # NOQA (initialization)  #32 (line in Coconut source)
        self.assumed: T.List[int] = []  # NOQA (initialization)  #33 (line in Coconut source)
        #: if it's false for good, and if not, the assumptions that it's false because of
        self.hopeless = False  # NOQA (initialization)  #35 (line in Coconut source)
        self.blame: T.List[int] = []  # NOQA (initialization)  #36 (line in Coconut source)
        self.splits = 0  # NOQA (initialization)  #37 (line in Coconut source)
        self.patience = 3000  # NOQA (initialization)  #38 (line in Coconut source)

    # Adding to it:


    def literal(self) -> int:  #42 (line in Coconut source)
        """A new variable."""  #43 (line in Coconut source)
        self.grow(1)  #44 (line in Coconut source)
        return self.size  #45 (line in Coconut source)


    def clause(self, literals: _coconut.typing.Sequence[int]) -> None:  #47 (line in Coconut source)
        """Add a clause, at any time."""  #48 (line in Coconut source)
        self.backtrack(0)  #49 (line in Coconut source)
        needed = [x for x in set(literals) if self.values[x] is not False]  #50 (line in Coconut source)
        if any((self.values[x] or -x in needed for x in needed)):  #51 (line in Coconut source)
            return  #52 (line in Coconut source)
        if len(needed) >= 2:  #53 (line in Coconut source)
            self.watch(needed)  #54 (line in Coconut source)
        elif needed:  #55 (line in Coconut source)
            self.assign(needed[0], None)  #56 (line in Coconut source)
        else:  #57 (line in Coconut source)
            self.hopeless = True  # NOQA (a search is mutable)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def number(self, whole: bool) -> int:  #60 (line in Coconut source)
        """A new variable of Simplex's."""  #61 (line in Coconut source)
        self.whole.append(whole)  # NOQA (the solver's state)  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.numbers.variable)()  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def total(self, parts: Linear, whole: bool) -> int:  #65 (line in Coconut source)
        """A variable of Simplex's that's a sum of others."""  #66 (line in Coconut source)
        self.whole.append(whole)  # NOQA (the solver's state)  #67 (line in Coconut source)
        return _coconut_tail_call_of(self.numbers.sum)(parts)  #68 (line in Coconut source)


    def at_most(self, var: int, limit: Near) -> int:  #70 (line in Coconut source)
        """The literal that means that a variable of Simplex's is at most so much."""  #71 (line in Coconut source)
        known = self.bounds.setdefault(var, {})  # NOQA (the solver's state)  #72 (line in Coconut source)
        if limit not in known:  #73 (line in Coconut source)
            new = self.literal()  #74 (line in Coconut source)
            self.meanings[new] = (var, limit)  # NOQA (the solver's state)  #75 (line in Coconut source)
            # (what's at most 3 is at most 5, which Simplex would only find out after guessing)
            below = max((x for x in known if x < limit), default=None)  #77 (line in Coconut source)
            above = min((x for x in known if x > limit), default=None)  #78 (line in Coconut source)
            known[limit] = new  # NOQA (the solver's state)  #79 (line in Coconut source)
            if below is not None:  #80 (line in Coconut source)
                self.implied_by_bound(known[below], new)  #81 (line in Coconut source)
            if above is not None:  #82 (line in Coconut source)
                self.implied_by_bound(new, known[above])  #83 (line in Coconut source)
        return known[limit]  #84 (line in Coconut source)


    def implied_by_bound(self, x: int, y: int) -> None:  #86 (line in Coconut source)
        """Add that a literal implies another, where the search may be anywhere."""  #87 (line in Coconut source)
        if self.starts and (self.values[x] is not None or self.values[y] is not None):  #88 (line in Coconut source)
            # (there's one that has no value yet, so this can't be false now)
            unknown, known = (-x, y) if self.values[x] is None else (y, -x)  #90 (line in Coconut source)
            self.watch([unknown, known])  #91 (line in Coconut source)
            if self.values[known] is False:  #92 (line in Coconut source)
                self.assign_later(unknown, [unknown, known])  #93 (line in Coconut source)
        else:  #94 (line in Coconut source)
            self.clause([-x, y]) if not self.starts else self.watch([-x, y])  #95 (line in Coconut source)


    def assign_later(self, literal: int, reason: T.List[int]) -> None:  #97 (line in Coconut source)
        """What a clause implies that was added in the middle of a search."""  #98 (line in Coconut source)
        if self.values[literal] is None:  #99 (line in Coconut source)
            self.assign(literal, reason)  #100 (line in Coconut source)

    # Searching:


    @_coconut_tco  #104 (line in Coconut source)
    def solve(self, assumed: _coconut.typing.Sequence[int]=()) -> bool:  #104 (line in Coconut source)
        """Whether there's a solution in which the assumptions are true."""  #105 (line in Coconut source)
        self.backtrack(0)  #106 (line in Coconut source)
        self.assumed = list(assumed)  # NOQA (a search is mutable)  #107 (line in Coconut source)
        self.blame = []  # NOQA (a search is mutable)  #108 (line in Coconut source)
        self.splits = 0  # NOQA (a search is mutable)  #109 (line in Coconut source)
        self.result = False if self.hopeless else None  # NOQA (a search is mutable)  #110 (line in Coconut source)
        return _coconut_tail_call_of(self.run)()  #111 (line in Coconut source)


    def backtrack(self, level: int) -> None:  #113 (line in Coconut source)
        super().backtrack(level)  #114 (line in Coconut source)
        if self.told > len(self.trail):  #115 (line in Coconut source)
            self.numbers.take_back(self.marks[len(self.trail)])  #116 (line in Coconut source)
            del self.marks[len(self.trail):]  # NOQA (a search is mutable)  #117 (line in Coconut source)
            self.told = len(self.trail)  # NOQA (a search is mutable)  #118 (line in Coconut source)


    def step(self) -> None:  #120 (line in Coconut source)
        self.propagate()  #121 (line in Coconut source)
        if self.conflict is None:  #122 (line in Coconut source)
            self.calculate()  #123 (line in Coconut source)
        if self.conflict is not None:  #124 (line in Coconut source)
            self.resolve(self.conflict)  #125 (line in Coconut source)
        elif len(self.trail) == self.size and len(self.starts) >= len(self.assumed):  #126 (line in Coconut source)
            self.finish()  #127 (line in Coconut source)
        elif self.conflicts >= self.until:  #128 (line in Coconut source)
            self.restart()  #129 (line in Coconut source)
        else:  #130 (line in Coconut source)
            self.guess()  #131 (line in Coconut source)


    def calculate(self) -> None:  #133 (line in Coconut source)
        """Tell Simplex about the newest bounds, and see whether they contradict each other."""  #134 (line in Coconut source)
        while self.conflict is None and self.told < len(self.trail):  #135 (line in Coconut source)
            self.marks.append(len(self.numbers.changes))  # NOQA (a search is mutable)  #136 (line in Coconut source)
            self.told += 1  # NOQA (a search is mutable)  #137 (line in Coconut source)
            self.contradicted(self.tell(self.trail[self.told - 1]))  #138 (line in Coconut source)
        if self.conflict is None:  #139 (line in Coconut source)
            self.contradicted(self.numbers.check())  #140 (line in Coconut source)


    def contradicted(self, literals: _coconut.typing.Optional[Conflict]) -> None:  #142 (line in Coconut source)
        if literals is not None:  #143 (line in Coconut source)
            self.conflict = [-x for x in set(literals)]  # NOQA (a search is mutable)  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def tell(self, literal: int) -> _coconut.typing.Optional[Conflict]:  #146 (line in Coconut source)
        if abs(literal) not in self.meanings:  #147 (line in Coconut source)
            return None  #148 (line in Coconut source)
        var, limit = self.meanings[abs(literal)]  #149 (line in Coconut source)
        if literal > 0:  #151 (line in Coconut source)
            return _coconut_tail_call_of(self.numbers.at_most)(var, limit, literal)  #151 (line in Coconut source)
        # (not at most 3 is at least 4, or a little more than 3)
        return _coconut_tail_call_of(self.numbers.at_least)(  #153 (line in Coconut source)
                var,  #154 (line in Coconut source)
                near(limit[0] + 1) if self.whole[var] else near(limit[0], limit[1] + 1),  #155 (line in Coconut source)
                literal)  #156 (line in Coconut source)


    def resolve(self, clause: T.List[int]) -> None:  #160 (line in Coconut source)
        """Learn from a conflict, which may be one of earlier guesses."""  #161 (line in Coconut source)
        level = max((self.levels[abs(x)] for x in clause), default=0)  #162 (line in Coconut source)
        if level == 0:  #163 (line in Coconut source)
            self.hopeless = True  # NOQA (a search is mutable)  #164 (line in Coconut source)
            self.result = False  # NOQA (a search is mutable)  #165 (line in Coconut source)
        else:  #166 (line in Coconut source)
            self.backtrack(level)  #167 (line in Coconut source)
            self.learn(clause)  #168 (line in Coconut source)


    def guess(self) -> None:  #170 (line in Coconut source)
        """Take the next assumption, or guess if they're all taken."""  #171 (line in Coconut source)
        if len(self.starts) >= len(self.assumed):  #172 (line in Coconut source)
            super().guess()  #173 (line in Coconut source)
            return  #174 (line in Coconut source)
        literal = self.assumed[len(self.starts)]  #175 (line in Coconut source)
        if self.values[literal] is False:  #176 (line in Coconut source)
            self.blame = [literal, *self.causes(-literal)]  # NOQA (a search is mutable)  #177 (line in Coconut source)
            self.result = False  # NOQA (a search is mutable)  #178 (line in Coconut source)
            return  #179 (line in Coconut source)
        self.starts.append(len(self.trail))  # NOQA (the solver's state)  #180 (line in Coconut source)
        if self.values[literal] is None:  #181 (line in Coconut source)
            self.assign(literal, None)  #182 (line in Coconut source)


    def causes(self, literal: int) -> T.List[int]:  #184 (line in Coconut source)
        """The assumptions that made a literal true."""  #185 (line in Coconut source)
        wanted = {abs(literal)}  #186 (line in Coconut source)

        def look(x: int) -> T.List[int]:  #188 (line in Coconut source)
            reason = self.reasons[abs(x)]  #189 (line in Coconut source)
            if abs(x) not in wanted or self.levels[abs(x)] == 0:  #190 (line in Coconut source)
                return []  #191 (line in Coconut source)
            if reason is None:  #192 (line in Coconut source)
                return [x,]  #193 (line in Coconut source)
            wanted.update(map(abs, reason))  # NOQA (only used here)  #194 (line in Coconut source)
            return []  #195 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"int": lambda: int, "T": lambda: T})  #188 (line in Coconut source)


        return [y for x in reversed(self.trail) for y in look(x)]  #197 (line in Coconut source)


    def finish(self) -> None:  #199 (line in Coconut source)
        """Everything has a value, but whole numbers may not be whole yet."""  #200 (line in Coconut source)
        var = (next((  #201 (line in Coconut source)
            i for i, whole in enumerate(self.whole)  #202 (line in Coconut source)
            if whole  #203 (line in Coconut source)
            and  #204 (line in Coconut source)
            not _is_whole(self.numbers.values[i]))  #208 (line in Coconut source)
            , None) if  #209 (line in Coconut source)
            (__coconut_none_coalesce_0__ := next((  #206 (line in Coconut source)
            i for i, whole in enumerate(self.whole)  #207 (line in Coconut source)
            if whole  #208 (line in Coconut source)
            and i not in self.numbers.rows  #204 (line in Coconut source)
            and not _is_whole(self.numbers.values[i]))  #205 (line in Coconut source)
            , None)) is None else __coconut_none_coalesce_0__)  #206 (line in Coconut source)
        if var is None:  #210 (line in Coconut source)
            self.result = True  # NOQA (a search is mutable)  #211 (line in Coconut source)
            return  #212 (line in Coconut source)
        self.splits += 1  # NOQA (a search is mutable)  #213 (line in Coconut source)
        if self.splits > self.patience:  #214 (line in Coconut source)
            raise Undecided("no whole numbers were found after many tries")  #215 (line in Coconut source)
        self.at_most(var, near(self.numbers.values[var][0] // 1))  #216 (line in Coconut source)


    def whether(self, literal: int) -> bool:  #218 (line in Coconut source)
        """What a literal is in the solution."""  #219 (line in Coconut source)
        return bool(self.values[literal])  #220 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #220 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #220 (line in Coconut source)

def _is_whole(x: Near) -> bool:  #223 (line in Coconut source)
    return x[0].denominator == 1 and x[1] == 0  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_whole)  #223 (line in Coconut source)


__all__ = ["Arithmetic", "Undecided"]  #226 (line in Coconut source)
