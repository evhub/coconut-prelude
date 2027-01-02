#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa065631b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Solver/Simplex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Solver.Simplex: whether linear inequalities can all be true, by the simplex method as
SMT solvers have it (Dutertre and de Moura, A Fast Linear-Arithmetic Solver for DPLL(T)):
bounds can be added and taken back, and when they contradict each other, it's known which of
them do.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from fractions import Fraction  #9 (line in Coconut source)


#: a number, and how many times something that's smaller than any number to add to it, so that
#: x < 3 is that x is at most (3, -1)
if TYPE_CHECKING:  #14 (line in Coconut source)
    Near = _coconut.TypeAliasType("Near", '(_coconut.typing.Tuple[T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Near = _coconut_type_alias('Near', '(_coconut.typing.Tuple[T.Any, T.Any])', _coconut.globals())  #14 (line in Coconut source)


#: a bound of a variable, and the literal that's true because of which there is one
if TYPE_CHECKING:  #17 (line in Coconut source)
    _Bound = _coconut.TypeAliasType("_Bound", '(_coconut.typing.Tuple[Near, int])')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _Bound = _coconut_type_alias('_Bound', '(_coconut.typing.Tuple[Near, int])', _coconut.globals())  #17 (line in Coconut source)


#: a sum of variables with their factors
if TYPE_CHECKING:  #20 (line in Coconut source)
    Linear = _coconut.TypeAliasType("Linear", 'T.Dict[int, T.Any]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Linear = _coconut_type_alias('Linear', 'T.Dict[int, T.Any]', _coconut.globals())  #20 (line in Coconut source)


#: the literals of bounds that can't all be true
if TYPE_CHECKING:  #23 (line in Coconut source)
    Conflict = _coconut.TypeAliasType("Conflict", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Conflict = _coconut_type_alias('Conflict', 'T.List[int]', _coconut.globals())  #23 (line in Coconut source)



def exact(x: T.Any) -> T.Any:  #26 (line in Coconut source)
    """A number as an int if it's one, which is faster."""  #27 (line in Coconut source)
    return x.numerator if x.denominator == 1 else x  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exact)  #26 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def ratio(x: T.Any, y: T.Any) -> T.Any:  #31 (line in Coconut source)
    return _coconut_tail_call_of(exact)(Fraction(x, 1) / y)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ratio)  #31 (line in Coconut source)


def near(x: T.Any, by: int=0) -> Near:  #35 (line in Coconut source)
    return (x, by)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #35 (line in Coconut source)


def _moved(x: Near, factor: T.Any, y: Near) -> Near:  #38 (line in Coconut source)
    """x + factor * y"""  #39 (line in Coconut source)
    return (exact(x[0] + factor * y[0]), exact(x[1] + factor * y[1]))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #38 (line in Coconut source)


class Simplex():  #43 (line in Coconut source)
    """
    Variables, some of which are sums of the others, and bounds of them. The sums' variables (the
    basic ones) change all the time.
    """  #47 (line in Coconut source)

    def __init__(self) -> None:  #49 (line in Coconut source)
        #: what each variable is now, which is always within its bounds for those that aren't basic
        self.values: T.List[Near] = []  # NOQA (initialization)  #51 (line in Coconut source)
        self.lower: T.List[_coconut.typing.Optional[_Bound]] = []  # NOQA (initialization)  #52 (line in Coconut source)
        self.upper: T.List[_coconut.typing.Optional[_Bound]] = []  # NOQA (initialization)  #53 (line in Coconut source)
        #: each basic variable, as a sum of others
        self.rows: T.Dict[int, Linear] = {}  # NOQA (initialization)  #55 (line in Coconut source)
        #: which rows each variable is in
        self.columns: T.List[T.Set[int]] = []  # NOQA (initialization)  #57 (line in Coconut source)
        #: the bounds that were there before the newer ones, and which literal each of those is from
        self.changes: T.List[(_coconut.typing.Tuple[int, bool, _coconut.typing.Optional[_Bound], int])] = []  # NOQA (initialization)  #59 (line in Coconut source)
        #: the basic variables that could be outside of their bounds
        self.suspects: T.Set[int] = set()  # NOQA (initialization)  #61 (line in Coconut source)


    def variable(self) -> int:  #63 (line in Coconut source)
        """A new variable."""  #64 (line in Coconut source)
        self.values.append((0, 0))  # NOQA (a solver's state)  #65 (line in Coconut source)
        self.lower.append(None)  # NOQA (a solver's state)  #66 (line in Coconut source)
        self.upper.append(None)  # NOQA (a solver's state)  #67 (line in Coconut source)
        self.columns.append(set())  # NOQA (a solver's state)  #68 (line in Coconut source)
        return len(self.values) - 1  #69 (line in Coconut source)


    def sum(self, parts: Linear) -> int:  #71 (line in Coconut source)
        """A new variable that's a sum of others."""  #72 (line in Coconut source)
        new = self.variable()  #73 (line in Coconut source)
        row: Linear = {}  #74 (line in Coconut source)

        def add(var: int, factor: T.Any) -> None:  #76 (line in Coconut source)
            if var in self.rows:  #77 (line in Coconut source)
                self.add_to(row, factor, self.rows[var])  #78 (line in Coconut source)
            else:  #79 (line in Coconut source)
                self.add_to(row, factor, {var: 1})  #80 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"int": lambda: int, "T": lambda: T})  #76 (line in Coconut source)


        consume(starmap(add, parts.items()))  #82 (line in Coconut source)
        self.put_row(new, row)  #83 (line in Coconut source)
        self.values[new] = self.worth(row)  # NOQA (a solver's state)  #84 (line in Coconut source)
        return new  #85 (line in Coconut source)


    def add_to(self, row: Linear, factor: T.Any, other: Linear) -> None:  #87 (line in Coconut source)
        """Add a multiple of a sum to another one, in place."""  #88 (line in Coconut source)
        consume(starmap(_coconut_partial(self.add_part, row, factor), other.items()))  #89 (line in Coconut source)


    def add_part(self, row: Linear, factor: T.Any, var: int, part: T.Any) -> None:  #91 (line in Coconut source)
        total = exact(row.get(var, 0) + factor * part)  #92 (line in Coconut source)
        if total:  #93 (line in Coconut source)
            row[var] = total  # NOQA (a solver's state)  #94 (line in Coconut source)
        else:  #95 (line in Coconut source)
            row.pop(var, None)  # NOQA (a solver's state)  #96 (line in Coconut source)


    def put_row(self, var: int, row: Linear) -> None:  #98 (line in Coconut source)
        self.rows[var] = row  # NOQA (a solver's state)  #99 (line in Coconut source)
        consume((self.columns[x].add(var) for x in row))  #100 (line in Coconut source)


    def worth(self, row: Linear) -> Near:  #102 (line in Coconut source)
        """What a sum is now."""  #103 (line in Coconut source)
        return (  #104 (line in Coconut source)
            exact(sum((factor * self.values[x][0] for x, factor in row.items()))),  #105 (line in Coconut source)
            exact(sum((factor * self.values[x][1] for x, factor in row.items()))))  #106 (line in Coconut source)

    # Bounds:


    def at_most(self, var: int, limit: Near, literal: int) -> _coconut.typing.Optional[Conflict]:  #111 (line in Coconut source)
        """Add that a variable is at most so much; or what that contradicts."""  #112 (line in Coconut source)
        now, other = self.upper[var], self.lower[var]  #113 (line in Coconut source)
        if now is not None and now[0] <= limit:  #114 (line in Coconut source)
            return None  #115 (line in Coconut source)
        if other is not None and limit < other[0]:  #116 (line in Coconut source)
            return [literal, other[1]]  #117 (line in Coconut source)
        self.changes.append((var, True, now, literal))  # NOQA (a solver's state)  #118 (line in Coconut source)
        self.upper[var] = (limit, literal)  # NOQA (a solver's state)  #119 (line in Coconut source)
        self.noticed(var, limit if self.values[var] > limit else None)  #120 (line in Coconut source)
        return None  #121 (line in Coconut source)


    def at_least(self, var: int, limit: Near, literal: int) -> _coconut.typing.Optional[Conflict]:  #123 (line in Coconut source)
        now, other = self.lower[var], self.upper[var]  #124 (line in Coconut source)
        if now is not None and now[0] >= limit:  #125 (line in Coconut source)
            return None  #126 (line in Coconut source)
        if other is not None and limit > other[0]:  #127 (line in Coconut source)
            return [literal, other[1]]  #128 (line in Coconut source)
        self.changes.append((var, False, now, literal))  # NOQA (a solver's state)  #129 (line in Coconut source)
        self.lower[var] = (limit, literal)  # NOQA (a solver's state)  #130 (line in Coconut source)
        self.noticed(var, limit if self.values[var] < limit else None)  #131 (line in Coconut source)
        return None  #132 (line in Coconut source)


    def noticed(self, var: int, limit: _coconut.typing.Optional[Near]) -> None:  #134 (line in Coconut source)
        """A variable has to be somewhere else, if it isn't a basic one that waits for a check."""  #135 (line in Coconut source)
        if limit is not None:  #136 (line in Coconut source)
            if var in self.rows:  #137 (line in Coconut source)
                self.suspects.add(var)  # NOQA (a solver's state)  #138 (line in Coconut source)
            else:  #139 (line in Coconut source)
                self.move(var, _moved(limit, -1, self.values[var]))  #140 (line in Coconut source)


    def take_back(self, size: int) -> None:  #142 (line in Coconut source)
        """Take the newest changes back, until there are so many left."""  #143 (line in Coconut source)
        while len(self.changes) > size:  #144 (line in Coconut source)
            self.undo(*self.changes.pop())  # NOQA (a solver's state)  #145 (line in Coconut source)


    def undo(self, var: int, is_upper: bool, before: _coconut.typing.Optional[_Bound], _literal: int) -> None:  #147 (line in Coconut source)
        if is_upper:  #148 (line in Coconut source)
            self.upper[var] = before  # NOQA (a solver's state)  #149 (line in Coconut source)
        else:  #150 (line in Coconut source)
            self.lower[var] = before  # NOQA (a solver's state)  #151 (line in Coconut source)

    # Solving:


    def move(self, var: int, by: Near) -> None:  #155 (line in Coconut source)
        """Add to a variable that isn't basic, and so to those that are sums with it."""  #156 (line in Coconut source)
        self.values[var] = _moved(self.values[var], 1, by)  # NOQA (a solver's state)  #157 (line in Coconut source)
        consume((self.follow(row, self.rows[row][var], by) for row in self.columns[var]))  #158 (line in Coconut source)


    def follow(self, row: int, factor: T.Any, by: Near) -> None:  #160 (line in Coconut source)
        self.values[row] = _moved(self.values[row], factor, by)  # NOQA (a solver's state)  #161 (line in Coconut source)
        self.suspects.add(row)  # NOQA (a solver's state)  #162 (line in Coconut source)


    def pivot(self, basic: int, other: int) -> None:  #164 (line in Coconut source)
        """Swap a basic variable with one of its row: that one is the sum now."""  #165 (line in Coconut source)
        row = self.rows.pop(basic)  # NOQA (a solver's state)  #166 (line in Coconut source)
        factor = row.pop(other)  # NOQA (a solver's state)  #167 (line in Coconut source)
        consume((self.columns[x].discard(basic) for x in (*row, other)))  #168 (line in Coconut source)
        new: Linear = {  #169 (line in Coconut source)
            basic: ratio(1, factor), **{x: ratio(-y, factor) for x, y in row.items()}}  #170 (line in Coconut source)
        users = list(self.columns[other])  #172 (line in Coconut source)
        consume((self.replace(user, other, new) for user in users))  #173 (line in Coconut source)
        self.columns[other] = set()  # NOQA (a solver's state)  #174 (line in Coconut source)
        self.put_row(other, new)  #175 (line in Coconut source)


    def replace(self, user: int, var: int, new: Linear) -> None:  #177 (line in Coconut source)
        """Put a sum in the place of a variable, in another sum."""  #178 (line in Coconut source)
        row = self.rows[user]  #179 (line in Coconut source)
        factor = row.pop(var)  # NOQA (a solver's state)  #180 (line in Coconut source)
        before = [x for x in new if x in row]  #181 (line in Coconut source)
        self.add_to(row, factor, new)  #182 (line in Coconut source)
        consume((self.columns[x].add(user) for x in new if x in row))  #183 (line in Coconut source)
        consume((self.columns[x].discard(user) for x in before if x not in row))  #184 (line in Coconut source)


    def outside(self, var: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bool, Near])]:  #186 (line in Coconut source)
        """Whether a variable is above or below its bounds (and the bound), or neither."""  #187 (line in Coconut source)
        value, low, high = self.values[var], self.lower[var], self.upper[var]  #188 (line in Coconut source)
        return (  #189 (line in Coconut source)
            (False, low[0]) if low is not None and value < low[0]  #190 (line in Coconut source)
            else (True, high[0]) if high is not None and value > high[0]  #191 (line in Coconut source)
            else None)  #192 (line in Coconut source)


    def check(self) -> _coconut.typing.Optional[Conflict]:  #195 (line in Coconut source)
        """Find values within all bounds, or the literals of bounds that contradict each other."""  #196 (line in Coconut source)
        conflict: T.List[Conflict] = []  #197 (line in Coconut source)
        while self.suspects and not conflict:  #198 (line in Coconut source)
            conflict.extend(self.repair(min(self.suspects)))  # NOQA (only used here)  #199 (line in Coconut source)
        return conflict[0] if conflict else None  #200 (line in Coconut source)


    def repair(self, basic: int) -> T.List[Conflict]:  #202 (line in Coconut source)
        """Bring a basic variable back within its bounds."""  #203 (line in Coconut source)
        problem = self.outside(basic) if basic in self.rows else None  #204 (line in Coconut source)
        if problem is None:  #205 (line in Coconut source)
            self.suspects.discard(basic)  # NOQA (a solver's state)  #206 (line in Coconut source)
            return []  #207 (line in Coconut source)
        above, limit = problem  #208 (line in Coconut source)
        row = self.rows[basic]  #209 (line in Coconut source)
        # (always the first one that can move, so that this ends)
        other = min(  #211 (line in Coconut source)
            (x for x, y in row.items() if self.can_move(x, (y > 0) != above)),  #212 (line in Coconut source)
            default=None)  #213 (line in Coconut source)
        if other is None:  #215 (line in Coconut source)
            bound = self.upper[basic] if above else self.lower[basic]  #216 (line in Coconut source)
            return [[  #217 (line in Coconut source)
                T.cast(T.Any, bound)[1], *(  #218 (line in Coconut source)
                    T.cast(T.Any, self.upper[x] if (y > 0) != above else self.lower[x])[  #220 (line in Coconut source)
                        1]  #221 (line in Coconut source)
                    for x, y in row.items())],]  #223 (line in Coconut source)
        factor = row[other]  #226 (line in Coconut source)
        gap = _moved(limit, -1, self.values[basic])  #227 (line in Coconut source)
        by = (ratio(gap[0], factor), ratio(gap[1], factor))  #228 (line in Coconut source)
        self.move(other, by)  #229 (line in Coconut source)
        self.pivot(basic, other)  #230 (line in Coconut source)
        self.suspects.add(other)  # NOQA (a solver's state)  #231 (line in Coconut source)
        return []  #232 (line in Coconut source)


    def can_move(self, var: int, up: bool) -> bool:  #234 (line in Coconut source)
        """Whether a variable isn't at the end of its bounds."""  #235 (line in Coconut source)
        _coconut_where_bound_0 = self.upper[var] if up else self.lower[var]  #239 (line in Coconut source)

        return (_coconut_where_bound_0 is None or self.values[var] < _coconut_where_bound_0[0]) if up else (  #236 (line in Coconut source)
            _coconut_where_bound_0 is None or self.values[var] > _coconut_where_bound_0[0])  #237 (line in Coconut source)


    @_coconut_tco  #241 (line in Coconut source)
    def maximize(self, var: int) -> _coconut.typing.Optional[Near]:  #241 (line in Coconut source)
        """
        Move the variables so that one of them is as large as it can be while all of the bounds
        hold (which they have to already), or None if there's no limit.
        """  #245 (line in Coconut source)
        if var not in self.rows:  #246 (line in Coconut source)
            if not self.columns[var]:  #247 (line in Coconut source)
                end = self.upper[var]  #248 (line in Coconut source)
                if end is not None:  #249 (line in Coconut source)
                    self.move(var, _moved(end[0], -1, self.values[var]))  #250 (line in Coconut source)
                return None if end is None else end[0]  #251 (line in Coconut source)
            # (as a sum, it can be followed while others change)
            self.pivot(min(self.columns[var]), var)  #253 (line in Coconut source)
        row = self.rows[var]  #254 (line in Coconut source)
        other = min((x for x, y in row.items() if self.can_move(x, y > 0)), default=None)  #255 (line in Coconut source)
        if other is None:  #256 (line in Coconut source)
            return self.values[var]  #257 (line in Coconut source)
        up = row[other] > 0  #258 (line in Coconut source)
        own = self.upper[other] if up else self.lower[other]  #259 (line in Coconut source)
        steps = [  #260 (line in Coconut source)
            *([] if own is None else [(_distance(self.values[other], own[0], 1), -1),]), *(  #261 (line in Coconut source)
                (_distance(self.values[user], bound[0], factor), user)  #263 (line in Coconut source)
                for user in self.columns[other]  #264 (line in Coconut source)
                for factor in (self.rows[user][other],)  #265 (line in Coconut source)
                for bound in (  #266 (line in Coconut source)
                    self.upper[user] if (factor > 0) == up else self.lower[user],)  #267 (line in Coconut source)
                if bound is not None)]  #269 (line in Coconut source)
        if not steps:  #272 (line in Coconut source)
            return None  #273 (line in Coconut source)
        far = min(steps, key=(lambda found: ((abs_(found[0])), found[1])))  #274 (line in Coconut source)
        self.move(other, far[0])  #275 (line in Coconut source)
        if far[1] == var:  #276 (line in Coconut source)
            return self.values[var]  #277 (line in Coconut source)
        if far[1] >= 0:  #278 (line in Coconut source)
            self.pivot(far[1], other)  #279 (line in Coconut source)
        return _coconut_tail_call_of(self.maximize)(var)  #280 (line in Coconut source)


    def smallest(self) -> Fraction:  #282 (line in Coconut source)
        """A number that's small enough to stand for what's smaller than any number."""  #283 (line in Coconut source)
        limits = [  #284 (line in Coconut source)
            Fraction(exact(a[0] - b[0])) / (b[1] - a[1])  #285 (line in Coconut source)
            for var, value in enumerate(self.values)  #286 (line in Coconut source)
            for a, b in (*([]  #287 (line in Coconut source)
                    if self.lower[var] is None  #290 (line in Coconut source)
                    else [(value, T.cast(T.Any, self.lower[var])[0]),]), *([]  #291 (line in Coconut source)
                    if self.upper[var] is None  #295 (line in Coconut source)
                    else [(T.cast(T.Any, self.upper[var])[0], value),]))  #296 (line in Coconut source)
            if a[1] < b[1]]  #299 (line in Coconut source)
        return min([Fraction(1), *limits])  #301 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #301 (line in Coconut source)

def _distance(now: Near, limit: Near, factor: T.Any) -> Near:  #304 (line in Coconut source)
    _coconut_where_gap_0 = _moved(limit, -1, now)  #306 (line in Coconut source)


    return (ratio(_coconut_where_gap_0[0], factor), ratio(_coconut_where_gap_0[1], factor))  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distance)  #304 (line in Coconut source)


def abs_(x: Near) -> Near:  #309 (line in Coconut source)
    return (-x[0], -x[1]) if x < (0, 0) else x  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs_)  #309 (line in Coconut source)


__all__ = ["Conflict", "Linear", "Near", "Simplex", "exact", "near", "ratio"]  #312 (line in Coconut source)
