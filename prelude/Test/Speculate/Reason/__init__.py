#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd17add17

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/Speculate/Reason/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Reason: reasoning with equations, by rewriting expressions.

A Thy (a theory) has rules, which rewrite an expression to a lesser one, and
equations such as x + y == y + x, whose sides aren't either. complete finds
more of them, as Knuth and Bendix did, until expressions that are equal by the
equations are rewritten to the same one, in most cases:

    thy = theorize([(plus(x, zero), x), (plus(x, y), plus(y, x))])
    equivalent(thy, plus(plus(zero, y), x), plus(x, y)) is True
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Data.Express.Canon import canonicalize  #15 (line in Coconut source)
from prelude.Data.Express.Canon import canonicalizeWith  #15 (line in Coconut source)
from prelude.Data.Express.Core import App  #16 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #16 (line in Coconut source)
from prelude.Data.Express.Core import exprKey  #16 (line in Coconut source)
from prelude.Data.Express.Core import isConst  #16 (line in Coconut source)
from prelude.Data.Express.Core import nubSubexprs  #16 (line in Coconut source)
from prelude.Data.Express.Core import showExpr  #16 (line in Coconut source)
from prelude.Data.Express.Core import typ  #16 (line in Coconut source)
from prelude.Data.Express.Core import unfoldApp  #16 (line in Coconut source)
from prelude.Data.Express.Core import Value  #16 (line in Coconut source)
from prelude.Data.Express.Fold import foldPair  #27 (line in Coconut source)
from prelude.Data.Express.Fold import unfoldPair  #27 (line in Coconut source)
from prelude.Data.Express.Instances import Instances  #28 (line in Coconut source)
from prelude.Data.Express.Instances import lookupNames  #28 (line in Coconut source)
from prelude.Data.Express.Map import renameVarsBy  #29 (line in Coconut source)
from prelude.Data.Express.Map import substituteValues  #29 (line in Coconut source)
from prelude.Data.Express.Match import hasInstanceOf  #30 (line in Coconut source)
from prelude.Data.Express.Match import isInstanceOf  #30 (line in Coconut source)
from prelude.Data.Express.Match import matching  #30 (line in Coconut source)
from prelude.Data.Express.Utils import typeKey  #31 (line in Coconut source)
from prelude.Test.Speculate.Testing import hasCanonInstanceOf  #32 (line in Coconut source)
from prelude.Test.Speculate.Testing import unification  #32 (line in Coconut source)
import prelude.Test.Speculate.Reason.Order as _Order  #33 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Speculate.Reason.Order")  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Test.Speculate.Reason.Order import *  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    Equation = _coconut.TypeAliasType("Equation", '(_coconut.typing.Tuple[Expr, Expr])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Equation = _coconut_type_alias('Equation', '(_coconut.typing.Tuple[Expr, Expr])', _coconut.globals())  #37 (line in Coconut source)



def _flip(equation: Equation) -> Equation:  #40 (line in Coconut source)
    return (equation[1], equation[0])  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flip)  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _nub_sorted(equations: _coconut.typing.Iterable[Equation]) -> _coconut.typing.Sequence[Equation]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(sorted)(frozenset(equations), key=(lambda pair: (exprKey(pair[0]), exprKey(pair[1]))))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub_sorted)  #43 (line in Coconut source)


class Thy():  #47 (line in Coconut source)
    """
    data Thy = Thy { rules :: [Rule], equations :: [Equation], … }
    -- a theory: canReduceTo is the order that rules go down by, sortKey what
    --  sorts equations, closureLimit how many steps equivalent takes with
    --  equations, and keepE says which expressions are small enough to have
    --  rules of their own
    """  #54 (line in Coconut source)

    def __init__(  #56 (line in Coconut source)
        self,  #57 (line in Coconut source)
        rules: _coconut.typing.Sequence[Equation]=(),  #58 (line in Coconut source)
        equations: _coconut.typing.Sequence[Equation]=(),  #59 (line in Coconut source)
        canReduceTo: _coconut.typing.Callable[[Expr, Expr], bool]=dwo,  #60 (line in Coconut source)
        sortKey: _coconut.typing.Callable[[Expr], T.Any]=exprKey,  #61 (line in Coconut source)
        closureLimit: int=0,  #62 (line in Coconut source)
        keepE: _coconut.typing.Callable[[Expr], bool]=const(True),  #63 (line in Coconut source)
        invalid: _coconut.typing.Sequence[Equation]=()  #64 (line in Coconut source)
        ) -> None:  #65 (line in Coconut source)
        self.rules = rules  #66 (line in Coconut source)
        self.equations = equations  #67 (line in Coconut source)
        self.canReduceTo = canReduceTo  #68 (line in Coconut source)
        self.sortKey = sortKey  #69 (line in Coconut source)
        self.closureLimit = closureLimit  #70 (line in Coconut source)
        self.keepE = keepE  #71 (line in Coconut source)
        self.invalid = invalid  #72 (line in Coconut source)
        # what expressions are rewritten to, and the rules for each form of them
        self._normal: _coconut.typing.Callable[[Expr], Expr] = memoize(2**16)(self._normalize)  #74 (line in Coconut source)
        self._normal_e: _coconut.typing.Callable[[Expr], Expr] = memoize(2**16)(self._normalize_e)  #75 (line in Coconut source)
        self._rules_for: _coconut.typing.Callable[[Expr, int], _coconut.typing.Sequence[Equation]] = memoize(  #76 (line in Coconut source)
            _coconut_partial(_with_head, rules))  #77 (line in Coconut source)
        self._equations_for: _coconut.typing.Callable[[Expr, int], _coconut.typing.Sequence[Equation]] = memoize(  #79 (line in Coconut source)
            _coconut_partial(_with_head, [*equations, *map(_flip, equations)]))  #80 (line in Coconut source)


    def updated(self, **fields: T.Any) -> Thy:  #83 (line in Coconut source)
        """This theory with other fields."""  #84 (line in Coconut source)
        return Thy(**{  #85 (line in Coconut source)
                "rules": self.rules,  #87 (line in Coconut source)
                "equations": self.equations,  #88 (line in Coconut source)
                "canReduceTo": self.canReduceTo,  #89 (line in Coconut source)
                "sortKey": self.sortKey,  #90 (line in Coconut source)
                "closureLimit": self.closureLimit,  #91 (line in Coconut source)
                "keepE": self.keepE,  #92 (line in Coconut source)
                "invalid": self.invalid,  #93 (line in Coconut source)
                **fields})  #94 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            return (isinstance)(other, Thy) and _same(self, other)  #99 (line in Coconut source)
        else:  #99 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, Thy)  #99 (line in Coconut source)
            if not _coconut_tail_operand_0:  #99 (line in Coconut source)
                return _coconut_tail_operand_0  #99 (line in Coconut source)
            return _coconut_tail_call_of(_same)(self, other)  #99 (line in Coconut source)



    @_coconut_tco  #101 (line in Coconut source)
    def __hash__(self) -> int:  #101 (line in Coconut source)
        return _coconut_tail_call_of(hash)(tuple(self.rules))  #101 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __show__(self) -> str:  #103 (line in Coconut source)
        return _coconut_tail_call_of(showThy)(self)  #103 (line in Coconut source)


    def __repr__(self) -> str:  #105 (line in Coconut source)
        return f"<Thy of {len(self.rules)} rules and {len(self.equations)} equations>"  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def _normalize(self, e: Expr) -> Expr:  #108 (line in Coconut source)
        """An expression with the rules used wherever they can be, from the inside out."""  #109 (line in Coconut source)
        _coconut_where_inside_0 = _inside(self._normal, e)  #114 (line in Coconut source)
        _coconut_where_new_0 = next(_reduced(_coconut_where_inside_0, self._rules_for), None)  #115 (line in Coconut source)

        if _coconut_where_new_0 is None:  #112 (line in Coconut source)
            return _coconut_where_inside_0  #112 (line in Coconut source)
        return _coconut_tail_call_of(self._normal)(_coconut_where_new_0)  #112 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def _normalize_e(self, e: Expr) -> Expr:  #117 (line in Coconut source)
        """As _normalize, but equations are used too, if that gives a lesser expression."""  #118 (line in Coconut source)
        _coconut_where_inside_1 = _inside(self._normal_e, e)  #123 (line in Coconut source)
        _coconut_where_new_1 = (next((  #124 (line in Coconut source)
                other for other in _reduced(_coconut_where_inside_1, self._equations_for)  #126 (line in Coconut source)
                if self.canReduceTo(_coconut_where_inside_1, other)),  #127 (line in Coconut source)
            None) if  #129 (line in Coconut source)
            (__coconut_none_coalesce_0__ := next(_reduced(_coconut_where_inside_1, self._rules_for), None)) is None else __coconut_none_coalesce_0__)  #124 (line in Coconut source)


        if _coconut_where_new_1 is None:  #121 (line in Coconut source)
            return _coconut_where_inside_1  #121 (line in Coconut source)
        return _coconut_tail_call_of(self._normal_e)(_coconut_where_new_1)  #121 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def _inside(func: _coconut.typing.Callable[[Expr], Expr], e: Expr) -> Expr:  #133 (line in Coconut source)
    _coconut_where_new_func_0, _coconut_where_new_arg_0 = (  #137 (line in Coconut source)
        (func(e.func), func(e.arg)) if (isinstance)(e, App) else (e, e))  #138 (line in Coconut source)


    if not (isinstance)(e, App) or _coconut_where_new_func_0 is e.func and _coconut_where_new_arg_0 is e.arg:  #134 (line in Coconut source)
        return e  #134 (line in Coconut source)
    return _coconut_tail_call_of(App)(_coconut_where_new_func_0, _coconut_where_new_arg_0)  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #133 (line in Coconut source)


def _with_head(rules: _coconut.typing.Sequence[Equation], head: Expr, nargs: int) -> _coconut.typing.Sequence[Equation]:  #142 (line in Coconut source)
    """The rules that could rewrite an expression with this head, and so many arguments."""  #143 (line in Coconut source)
    return [  #144 (line in Coconut source)
        rule for rule in rules  #145 (line in Coconut source)
        if rule[0].nargs == nargs and rule[0].head == head  #146 (line in Coconut source)
        or rule[0].head.isVar and rule[0].nargs <= nargs]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_head)  #142 (line in Coconut source)


def _reduced(e: Expr, rules_for: _coconut.typing.Callable[[Expr, int], _coconut.typing.Sequence[Equation]]) -> T.Iterator[Expr]:  #151 (line in Coconut source)
    """What each of the rules makes of a whole expression."""  #152 (line in Coconut source)
    return (  #153 (line in Coconut source)
        substituteValues(after, found)  #154 (line in Coconut source)
        for before, after in rules_for(e.head, e.nargs)  #155 (line in Coconut source)
        if before.size <= e.size and (found := matching(e, before)) is not None)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduced)  #151 (line in Coconut source)


def _same(thy: Thy, other: Thy) -> bool:  #160 (line in Coconut source)
    return ([*thy.rules,] == [*other.rules,]  #161 (line in Coconut source)
        and [*thy.equations,] == [*other.equations,]  #162 (line in Coconut source)
        and thy.closureLimit == other.closureLimit)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #160 (line in Coconut source)


emptyThy: Thy = Thy()  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


def _eqn_key(thy: Thy, equation: Equation) -> T.Any:  #170 (line in Coconut source)
    """
    compareEqn :: Thy -> Equation -> Equation -> Ordering
    """  #173 (line in Coconut source)
    return (thy.sortKey(equation[0]), thy.sortKey(equation[1]))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eqn_key)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def okThy(thy: Thy) -> bool:  #177 (line in Coconut source)
    """
    okThy :: Thy -> Bool
    -- whether everything that should be true of a theory is
    """  #181 (line in Coconut source)
    _coconut_where_both_0 = [*thy.rules, *thy.equations]  #190 (line in Coconut source)


    if TYPE_CHECKING:  #182 (line in Coconut source)
        return (all((thy.canReduceTo(x, y) for x, y in thy.rules))  #183 (line in Coconut source)
            and all((thy.sortKey(x) >= thy.sortKey(y) for x, y in thy.equations))  #184 (line in Coconut source)
            and all((typ(x) == typ(y) for x, y in _coconut_where_both_0))  #185 (line in Coconut source)
            and all((canonicalizeEqn(thy, e) == e for e in thy.equations))  #186 (line in Coconut source)
            and all((canonicalizeRule(rule) == rule for rule in thy.rules))  #187 (line in Coconut source)
            and all((_keeps(thy, e) for e in _coconut_where_both_0)))  #188 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_tail_operand_1 = all((thy.canReduceTo(x, y) for x, y in thy.rules))  #183 (line in Coconut source)
        if not _coconut_tail_operand_1:  #184 (line in Coconut source)
            return _coconut_tail_operand_1  #184 (line in Coconut source)
        _coconut_tail_operand_1 = all((thy.sortKey(x) >= thy.sortKey(y) for x, y in thy.equations))  #184 (line in Coconut source)
        if not _coconut_tail_operand_1:  #185 (line in Coconut source)
            return _coconut_tail_operand_1  #185 (line in Coconut source)
        _coconut_tail_operand_1 = all((typ(x) == typ(y) for x, y in _coconut_where_both_0))  #185 (line in Coconut source)
        if not _coconut_tail_operand_1:  #186 (line in Coconut source)
            return _coconut_tail_operand_1  #186 (line in Coconut source)
        _coconut_tail_operand_1 = all((canonicalizeEqn(thy, e) == e for e in thy.equations))  #186 (line in Coconut source)
        if not _coconut_tail_operand_1:  #187 (line in Coconut source)
            return _coconut_tail_operand_1  #187 (line in Coconut source)
        _coconut_tail_operand_1 = all((canonicalizeRule(rule) == rule for rule in thy.rules))  #187 (line in Coconut source)
        if not _coconut_tail_operand_1:  #188 (line in Coconut source)
            return _coconut_tail_operand_1  #188 (line in Coconut source)
        return _coconut_tail_call_of(all)((_keeps(thy, e) for e in _coconut_where_both_0))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(okThy)  #177 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _keeps(thy: Thy, equation: Equation) -> bool:  #193 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        return thy.keepE(equation[0]) and thy.keepE(equation[1])  #194 (line in Coconut source)
    else:  #194 (line in Coconut source)
        _coconut_tail_operand_2 = thy.keepE(equation[0])  #194 (line in Coconut source)
        if not _coconut_tail_operand_2:  #194 (line in Coconut source)
            return _coconut_tail_operand_2  #194 (line in Coconut source)
        return _coconut_tail_call_of(thy.keepE)(equation[1])  #194 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeps)  #193 (line in Coconut source)


def keepUpToLength(limit: int) -> (_coconut.typing.Callable[[Expr], bool]):  #197 (line in Coconut source)
    """
    keepUpToLength :: Int -> Expr -> Bool
    """  #200 (line in Coconut source)
    return lambda e: e.size <= limit  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepUpToLength)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def keepMaxOf(equations: _coconut.typing.Sequence[Equation]) -> (_coconut.typing.Callable[[Expr], bool]):  #204 (line in Coconut source)
    """
    keepMaxOf :: [Equation] -> Expr -> Bool
    -- keeps those a little larger than any of these
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(keepUpToLength)(1 + max((e.size for pair in equations for e in pair), default=0))  #209 (line in Coconut source)


# Rewriting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepMaxOf)  #204 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def normalize(thy: Thy, e: Expr) -> Expr:  #215 (line in Coconut source)
    """
    normalize :: Thy -> Expr -> Expr
    -- rewrites an expression with the rules
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(thy._normal)(e)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def normalizeE(thy: Thy, e: Expr) -> Expr:  #223 (line in Coconut source)
    """
    normalizeE :: Thy -> Expr -> Expr
    -- and with the equations, where that gives something lesser
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(thy._normal_e)(e)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeE)  #223 (line in Coconut source)


def isNormal(thy: Thy, e: Expr) -> bool:  #231 (line in Coconut source)
    return normalizeE(thy, e) == e  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNormal)  #231 (line in Coconut source)


def isRootNormal(thy: Thy, e: Expr) -> bool:  #234 (line in Coconut source)
    """
    isRootNormal :: Thy -> Expr -> Bool
    -- whether no rule rewrites the whole expression
    """  #238 (line in Coconut source)
    return not any(((isInstanceOf)(e, before) for before, _ in thy.rules))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRootNormal)  #234 (line in Coconut source)


def isRootNormalE(thy: Thy, e: Expr) -> bool:  #242 (line in Coconut source)
    """
    isRootNormalE :: Thy -> Expr -> Bool
    """  #245 (line in Coconut source)
    return isRootNormal(thy, e) and not any(  #246 (line in Coconut source)
        (thy.canReduceTo(e, other)  #247 (line in Coconut source)
        for other in _reduced(e, thy._equations_for)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRootNormalE)  #242 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def reductions1(rule: Equation, e: Expr) -> _coconut.typing.Sequence[Expr]:  #252 (line in Coconut source)
        """
    reductions1 :: Rule -> Expr -> [Expr]
    -- what a rule makes of an expression when it's used in one place
    """  #252 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((rule,)))  #258 (line in Coconut source)
        _coconut_case_item_0 = rule  #258 (line in Coconut source)
        if _coconut.bool():  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #258 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #258 (line in Coconut source)
            before = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            if before.size > e.size:  #258 (line in Coconut source)
                return []  #258 (line in Coconut source)
        if _coconut.isinstance(e, App):  #259 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #259 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #259 (line in Coconut source)
            _coconut_case_e_0 = e  #260 (line in Coconut source)
            return [*_at_root(rule, _coconut_case_e_0),  #260 (line in Coconut source)
                *(new(arg) for new in reductions1(rule, func)),  #261 (line in Coconut source)
                *(func(new) for new in reductions1(rule, arg))]  #262 (line in Coconut source)
        return _at_root(rule, e)  #264 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('0 rule, e', {"rule": 'Equation', "e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #252 (line in Coconut source)
    def reductions1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    reductions1 :: Rule -> Expr -> [Expr]
    -- what a rule makes of an expression when it's used in one place
    """  #252 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #252 (line in Coconut source)
        if not _coconut_match_check_0:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #258 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #258 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_0[0]  #258 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_1  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                before = _coconut_match_set_name_before  #258 (line in Coconut source)
                e = _coconut_match_set_name_e  #258 (line in Coconut source)
                if before.size > e.size:  #258 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #258 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((before, _), e if before.size > e.size)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)

                    return []  #258 (line in Coconut source)
                else:  #258 (line in Coconut source)
                    _coconut_match_check_0 = False  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("rule" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rule")  #259 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #259 (line in Coconut source)
                    _coconut_match_set_name_rule = _coconut_match_temp_2  #259 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_3  #259 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, App, 'App', 2, data=False)  #259 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4[0]  #259 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4[1]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                rule = _coconut_match_set_name_rule  #259 (line in Coconut source)
                e = _coconut_match_set_name_e  #259 (line in Coconut source)
                func = _coconut_match_set_name_func  #259 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #259 (line in Coconut source)

                return [*_at_root(rule, e),  #260 (line in Coconut source)
                    *(new(arg) for new in reductions1(rule, func)),  #261 (line in Coconut source)
                    *(func(new) for new in reductions1(rule, arg))]  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("rule" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rule")  #264 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #264 (line in Coconut source)
                _coconut_match_set_name_rule = _coconut_match_temp_5  #264 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_6  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_0 = True  #264 (line in Coconut source)
            if _coconut_match_check_0:  #264 (line in Coconut source)
                rule = _coconut_match_set_name_rule  #264 (line in Coconut source)
                e = _coconut_match_set_name_e  #264 (line in Coconut source)

                return _coconut_tail_call_of(_at_root)(rule, e)  #264 (line in Coconut source)



        if _coconut_match_check_0 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def reductions1', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




def _at_root(rule: Equation, e: Expr) -> _coconut.typing.Sequence[Expr]:  #267 (line in Coconut source)
    _coconut_where_found_0 = matching(e, rule[0])  #269 (line in Coconut source)


    return [] if _coconut_where_found_0 is None else [substituteValues(rule[1], _coconut_where_found_0),]  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_root)  #267 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _closure(thy: Thy, e: Expr) -> _coconut.typing.Sequence[Expr]:  #272 (line in Coconut source)
    """What an expression is equal to in as many steps as closureLimit."""  #273 (line in Coconut source)
    return _coconut_tail_call_of(_closed)(  #274 (line in Coconut source)
        [*thy.equations, *map(_flip, thy.equations)],  #275 (line in Coconut source)
        thy.closureLimit,  #276 (line in Coconut source)
        frozenset(),  #277 (line in Coconut source)
        frozenset([normalizeE(thy, e),]))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closure)  #272 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _closed(rules: _coconut.typing.Sequence[Equation], steps: int, old: T.AbstractSet[Expr], new: T.AbstractSet[Expr]) -> _coconut.typing.Sequence[Expr]:  #282 (line in Coconut source)

        if steps == 0 or not new:  #289 (line in Coconut source)
            return [*new, *old]  #289 (line in Coconut source)
        _coconut_where_known_0 = old | new  #291 (line in Coconut source)
        _coconut_where_more_0 = frozenset(  #292 (line in Coconut source)
            (other for e in new for rule in rules for other in reductions1(rule, e)))  #293 (line in Coconut source)


        return _closed(rules, steps - 1, _coconut_where_known_0, _coconut_where_more_0 - _coconut_where_known_0)  #290 (line in Coconut source)

else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 rules, steps, old, new', {"rules": '_coconut.typing.Sequence[Equation]', "steps": 'int', "old": 'T.AbstractSet[Expr]', "new": 'T.AbstractSet[Expr]', "return": '_coconut.typing.Sequence[Expr]'})  #282 (line in Coconut source)
    def _closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("steps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("old" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("steps")  #289 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("old")  #289 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #289 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_temp_7  #289 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_8  #289 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_9  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #289 (line in Coconut source)
                old = _coconut_match_set_name_old  #289 (line in Coconut source)
                new = _coconut_match_set_name_new  #289 (line in Coconut source)
                if steps == 0 or not new:  #289 (line in Coconut source)

                    return [*new, *old]  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_1 = False  #289 (line in Coconut source)

        if not _coconut_match_check_1:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("rules" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("steps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("old" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rules")  #290 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("steps")  #290 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("old")  #290 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #290 (line in Coconut source)
                _coconut_match_set_name_rules = _coconut_match_temp_10  #290 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_match_temp_11  #290 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_12  #290 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_13  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_1 = True  #290 (line in Coconut source)
            if _coconut_match_check_1:  #290 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #290 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #290 (line in Coconut source)
                old = _coconut_match_set_name_old  #290 (line in Coconut source)
                new = _coconut_match_set_name_new  #290 (line in Coconut source)

                _coconut_where_known_0 = old | new  #291 (line in Coconut source)
                _coconut_where_more_0 = frozenset(  #292 (line in Coconut source)
                    (other for e in new for rule in rules for other in reductions1(rule, e)))  #293 (line in Coconut source)


                return _coconut_tail_call_of(_closed)(rules, steps - 1, _coconut_where_known_0, _coconut_where_more_0 - _coconut_where_known_0)  #290 (line in Coconut source)


        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _closed', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




def equivalent(thy: Thy, x: Expr, y: Expr) -> bool:  #297 (line in Coconut source)
    """
    equivalent :: Thy -> Expr -> Expr -> Bool
    -- whether two expressions are equal by a theory, as far as it can tell
    """  #301 (line in Coconut source)
    return normalizeE(thy, x) == normalizeE(thy, y) or thy.closureLimit > 0 and not (  #302 (line in Coconut source)
        (isdisjoint)(  #304 (line in Coconut source)
        frozenset((normalizeE(thy, e) for e in _closure(thy, normalizeE(thy, x)))),  #303 (line in Coconut source)
        [normalizeE(thy, e) for e in _closure(thy, normalizeE(thy, y))]))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalent)  #297 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def isdisjoint(xs: T.AbstractSet[Expr], ys: _coconut.typing.Sequence[Expr]) -> bool:  #308 (line in Coconut source)
    return _coconut_tail_call_of(xs.isdisjoint)(ys)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isdisjoint)  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def equivalentInstance(thy: Thy, x: Expr, y: Expr) -> bool:  #311 (line in Coconut source)
    """
    equivalentInstance :: Thy -> Expr -> Expr -> Bool
    -- whether the first is equal to something of the other's form
    """  #315 (line in Coconut source)
    _coconut_where_xs_0, _coconut_where_ys_0 = (  #319 (line in Coconut source)
        frozenset((normalizeE(thy, e) for e in _closure(thy, normalizeE(thy, side))))  #320 (line in Coconut source)
        for side in (x, y))  #321 (line in Coconut source)


    # Names and order:


    if TYPE_CHECKING:  #316 (line in Coconut source)
        return normalizeE(thy, x) == normalizeE(thy, y) or any(  #316 (line in Coconut source)
            ((isInstanceOf)(e, pattern) for e in _coconut_where_xs_0 for pattern in _coconut_where_ys_0))  #317 (line in Coconut source)
    else:  #316 (line in Coconut source)
        _coconut_tail_operand_3 = normalizeE(thy, x) == normalizeE(thy, y)  #316 (line in Coconut source)
        if _coconut_tail_operand_3:  #316 (line in Coconut source)
            return _coconut_tail_operand_3  #316 (line in Coconut source)
        return _coconut_tail_call_of(any)(  #316 (line in Coconut source)
            ((isInstanceOf)(e, pattern) for e in _coconut_where_xs_0 for pattern in _coconut_where_ys_0))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equivalentInstance)  #311 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def canonicalizeRule(rule: Equation) -> Equation:  #328 (line in Coconut source)
    """
    canonicalizeRule :: Rule -> Rule
    -- with variables called x, y, z, … in the order that they appear
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(canonicalizeRuleWith)([], rule)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeRule)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def canonicalizeRuleWith(instances: Instances, rule: Equation) -> Equation:  #336 (line in Coconut source)
    """
    canonicalizeRuleWith :: Instances -> Rule -> Rule
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(unfoldPair)(canonicalizeWith(_coconut_partial(lookupNames, instances), foldPair(rule)))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeRuleWith)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def canonicalizeEqn(thy: Thy, equation: Equation) -> Equation:  #343 (line in Coconut source)
    """
    canonicalizeEqn :: Thy -> Equation -> Equation
    -- as canonicalizeRule, with the greater side first
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(canonicalizeEqnWith)(thy, [], equation)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeEqn)  #343 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def canonicalizeEqnWith(  #351 (line in Coconut source)
    thy: Thy,  #352 (line in Coconut source)
    instances: Instances,  #353 (line in Coconut source)
    equation: Equation  #354 (line in Coconut source)
    ) -> Equation:  #355 (line in Coconut source)
    """
    canonicalizeEqnWith :: Thy -> Instances -> Equation -> Equation
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_flip)(  #359 (line in Coconut source)
        canonicalizeRuleWith(  #360 (line in Coconut source)
            instances,  #361 (line in Coconut source)
            equation if thy.sortKey(equation[0]) < thy.sortKey(equation[1])  #362 (line in Coconut source)
            else _flip(equation)))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeEqnWith)  #351 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def canonicalizeThyWith(instances: Instances, thy: Thy) -> Thy:  #368 (line in Coconut source)
    """
    canonicalizeThyWith :: Instances -> Thy -> Thy
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #372 (line in Coconut source)
        rules=[canonicalizeRuleWith(instances, rule) for rule in thy.rules],  #373 (line in Coconut source)
        equations=[canonicalizeEqnWith(thy, instances, e) for e in thy.equations])  #374 (line in Coconut source)


# Completing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeThyWith)  #368 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _ground_joinable(  #381 (line in Coconut source)
    thy: Thy,  #382 (line in Coconut source)
    rules_for: _coconut.typing.Callable[[Expr, int], _coconut.typing.Sequence[Equation]],  #383 (line in Coconut source)
    x: Expr,  #384 (line in Coconut source)
    y: Expr  #385 (line in Coconut source)
    ) -> bool:  #386 (line in Coconut source)
    """
    groundJoinable :: Thy -> Expr -> Expr -> Bool
    -- whether two expressions are equal by a theory whatever values their
    --  variables have, in one of a few ways; rules_for gives all that it has,
    --  either way around, by what it's about
    """  #392 (line in Coconut source)
    _coconut_where_xs_1 = unfoldApp(x)  #406 (line in Coconut source)
    _coconut_where_ys_1 = unfoldApp(y)  #407 (line in Coconut source)


    if TYPE_CHECKING:  #393 (line in Coconut source)
        return (x == y  #394 (line in Coconut source)
            or any((_matches_both(rule, x, y) for rule in rules_for(x.head, x.nargs))) or  #395 (line in Coconut source)
            len(_coconut_where_xs_1) == len(_coconut_where_ys_1) and _coconut_where_xs_1[0] == _coconut_where_ys_1[0] and all(  #396 (line in Coconut source)
                (_ground_joinable(thy, rules_for, a, b) for a, b in zip(_coconut_where_xs_1[1:], _coconut_where_ys_1[1:])))  #397 (line in Coconut source)
            or all(  #399 (line in Coconut source)
                (normalize(thy, substituteValues(x, order)) == normalize(  #400 (line in Coconut source)
                    thy, substituteValues(y, order))  #401 (line in Coconut source)
                for order in _constifications(tuple(_vars_together(x, y))))))  #403 (line in Coconut source)
    else:  #394 (line in Coconut source)
        _coconut_tail_operand_4 = x == y  #394 (line in Coconut source)
        if _coconut_tail_operand_4:  #395 (line in Coconut source)
            return _coconut_tail_operand_4  #395 (line in Coconut source)
        _coconut_tail_operand_4 = any((_matches_both(rule, x, y) for rule in rules_for(x.head, x.nargs)))  #395 (line in Coconut source)
        if _coconut_tail_operand_4:  #396 (line in Coconut source)
            return _coconut_tail_operand_4  #396 (line in Coconut source)
        if len(_coconut_where_xs_1) == len(_coconut_where_ys_1) and _coconut_where_xs_1[0] == _coconut_where_ys_1[0]:  #396 (line in Coconut source)
            _coconut_tail_operand_4 = all((_ground_joinable(thy, rules_for, a, b) for a, b in zip(_coconut_where_xs_1[1:], _coconut_where_ys_1[1:])))  #397 (line in Coconut source)
            if _coconut_tail_operand_4:  #397 (line in Coconut source)
                return _coconut_tail_operand_4  #397 (line in Coconut source)
        return _coconut_tail_call_of(all)((normalize(thy, substituteValues(x, order)) == normalize(  #400 (line in Coconut source)
                    thy, substituteValues(y, order))  #401 (line in Coconut source)
                for order in _constifications(tuple(_vars_together(x, y)))))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ground_joinable)  #381 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def groundJoinable(thy: Thy, x: Expr, y: Expr) -> bool:  #410 (line in Coconut source)
    return _coconut_tail_call_of(_ground_joinable)(  #410 (line in Coconut source)
        thy, _all_rules(thy), x, y)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groundJoinable)  #410 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _all_rules(thy: Thy) -> (_coconut.typing.Callable[[Expr, int], _coconut.typing.Sequence[Equation]]):  #415 (line in Coconut source)
    return _coconut_tail_call_of(memoize)(_coconut_partial(  #415 (line in Coconut source)
        _with_head, [  #416 (line in Coconut source)
            rule  #417 (line in Coconut source)
            for e in [*thy.rules, *thy.equations]  #418 (line in Coconut source)
            for rule in (e, _flip(e))]))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_rules)  #415 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _vars_together(x: Expr, y: Expr) -> _coconut.typing.Sequence[Expr]:  #424 (line in Coconut source)
    return _coconut_tail_call_of(sorted)(frozenset([*x.nubVars, *y.nubVars]), key=((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key")))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vars_together)  #424 (line in Coconut source)


def _matches_both(rule: Equation, x: Expr, y: Expr) -> bool:  #428 (line in Coconut source)
    """Whether a rule's variables stand for the same things in both."""  #429 (line in Coconut source)
    _coconut_where_left_0 = matching(x, rule[0])  #433 (line in Coconut source)


    return _coconut_where_left_0 is not None and (right := matching(y, rule[1])) is not None and (  #430 (line in Coconut source)
        {(v, e) for v, e in _coconut_where_left_0.items()} == {(v, e) for v, e in right.items()})  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches_both)  #428 (line in Coconut source)


@memoize(2**10)  #436 (line in Coconut source)
@_coconut_tco  #437 (line in Coconut source)
@_coconut_lazy_annotated  #437 (line in Coconut source)
def _constifications(vs: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[T.Mapping[Expr, Expr]]:  #437 (line in Coconut source)
    """
    constifications :: Expr -> [Expr]
    -- variables replaced with constants of the same names, in every order
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #442 (line in Coconut source)
        lambda so_far, ways: [{**known, **way} for known in so_far for way in ways],  #443 (line in Coconut source)
        (_orders(same) for same in collectby(((lambda _coconut_obj: _coconut_obj.tp) if TYPE_CHECKING else _coconut.operator.attrgetter("tp")), vs).values()), [{},])  #444 (line in Coconut source)



def _orders(vs: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[T.Mapping[Expr, Expr]]:  #449 (line in Coconut source)
    _coconut_where_constants_0 = [Value(v.head.name[1:], typ(v), None) for v in vs]  #451 (line in Coconut source)


    return [dict(zip(vs, order)) for order in _permutations(_coconut_where_constants_0)]  #450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_orders)  #449 (line in Coconut source)


def _permutations(es: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #454 (line in Coconut source)
    return [  #455 (line in Coconut source)
        [e, *rest]  #456 (line in Coconut source)
        for n, e in enumerate(es)  #457 (line in Coconut source)
        for rest in _permutations([*es[:n], *es[n + 1:]])  #458 (line in Coconut source)
        ] if es else [[],]  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_permutations)  #454 (line in Coconut source)


def _overlaps(x: Expr, y: Expr) -> _coconut.typing.Sequence[Expr]:  #462 (line in Coconut source)
    """What both sides of two rules could rewrite, in the same place or one inside the other."""  #463 (line in Coconut source)
    _coconut_where_x__0 = renameVarsBy((_coconut_complex_partial(_coconut.operator.add, {1: "1"}, 2, ())), x)  #471 (line in Coconut source)
    _coconut_where_y__0 = renameVarsBy((_coconut_complex_partial(_coconut.operator.add, {1: "2"}, 2, ())), y)  #472 (line in Coconut source)


    return [  #464 (line in Coconut source)
        *dict.fromkeys(  #465 (line in Coconut source)
            (canonicalize(substituteValues(_coconut_where_y__0, found))  #466 (line in Coconut source)
            for sub in nubSubexprs(_coconut_where_y__0)  #467 (line in Coconut source)
            if not sub.isVar and (found := unification(_coconut_where_x__0, sub)) is not None)),]  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlaps)  #462 (line in Coconut source)


@memoize(2**16)  #475 (line in Coconut source)
@_coconut_lazy_annotated  #476 (line in Coconut source)
def _critical(r: Equation, s: Equation) -> _coconut.typing.Sequence[Equation]:  #476 (line in Coconut source)
    """What two rules make of the same expression, if it isn't the same."""  #477 (line in Coconut source)
    return [  #478 (line in Coconut source)
        *dict.fromkeys(  #479 (line in Coconut source)
            ((a, b) if a.key >= b.key else (b, a)  #480 (line in Coconut source)
            for e in _overlaps(r[0], s[0])  #481 (line in Coconut source)
            for a in reductions1(r, e)  #482 (line in Coconut source)
            for b in reductions1(s, e)  #483 (line in Coconut source)
            if a != b)),]  #484 (line in Coconut source)



def criticalPairs(thy: Thy) -> _coconut.typing.Sequence[Equation]:  #489 (line in Coconut source)
    """
    criticalPairs :: Thy -> [(Expr,Expr)]
    """  #492 (line in Coconut source)
    return [  #493 (line in Coconut source)
        *dict.fromkeys(  #494 (line in Coconut source)
            (pair for r in thy.rules for s in thy.rules for pair in _critical(r, s))),]  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(criticalPairs)  #489 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def normalizedCriticalPairs(thy: Thy) -> _coconut.typing.Sequence[Equation]:  #500 (line in Coconut source)
    """
    normalizedCriticalPairs :: Thy -> [(Expr,Expr)]
    """  #503 (line in Coconut source)
    _coconut_where_rules_0 = _all_rules(thy)  #514 (line in Coconut source)


    return _coconut_tail_call_of(sorted)(  #504 (line in Coconut source)
        frozenset(  #505 (line in Coconut source)
            (canonicalizeEqn(thy, pair)  #506 (line in Coconut source)
            for pair in frozenset(  #507 (line in Coconut source)
                ((normalize(thy, x), normalize(thy, y)) for x, y in criticalPairs(thy)))  #508 (line in Coconut source)
            if pair[0] != pair[1] and not _ground_joinable(thy, _coconut_where_rules_0, *pair))),  #510 (line in Coconut source)
        key=_coconut_partial(_eqn_key, thy))  #512 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizedCriticalPairs)  #500 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def insert(equation: Equation, thy: Thy) -> Thy:  #517 (line in Coconut source)
    """
    insert :: Equation -> Thy -> Thy
    -- adds an equation, if it doesn't follow from the others, and completes
    --  the theory
    """  #522 (line in Coconut source)
    if normalize(thy, equation[0]) == normalize(thy, equation[1]):  #523 (line in Coconut source)
        return thy  #523 (line in Coconut source)
    return _coconut_tail_call_of(complete)(  #523 (line in Coconut source)
        thy.updated(  #524 (line in Coconut source)
            equations=_nub_sorted([canonicalizeEqn(thy, equation), *thy.equations])))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #517 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def append(thy: Thy, equations: _coconut.typing.Sequence[Equation]) -> Thy:  #530 (line in Coconut source)
    """
    append :: Thy -> [Equation] -> Thy
    -- adds equations, without completing the theory
    """  #534 (line in Coconut source)
    if equations:  #548 (line in Coconut source)
        return _coconut_tail_call_of(thy.updated)(  #535 (line in Coconut source)
            equations=_nub_sorted([  #536 (line in Coconut source)
                    *thy.equations, *(  #538 (line in Coconut source)
                        canonicalizeEqn(thy, (left, right))  #540 (line in Coconut source)
                        for left, right in (  #541 (line in Coconut source)
                            (normalize(thy, x), normalize(thy, y)) for x, y in equations)  #542 (line in Coconut source)
                        if left != right)]))  #544 (line in Coconut source)
    return thy  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #530 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def complete(thy: Thy) -> Thy:  #551 (line in Coconut source)
    """
    complete :: Thy -> Thy
    -- finds rules and equations that follow from those of a theory, until it
    --  knows them all, and leaves out those that others make unneeded
    """  #556 (line in Coconut source)
    while True:  #551 (line in Coconut source)
        _coconut_where_new_2 = (  #558 (line in Coconut source)
            (deduce)(  #566 (line in Coconut source)
            (collapse)(  #565 (line in Coconut source)
            (compose)(  #564 (line in Coconut source)
            (orient)(  #563 (line in Coconut source)
            (_delete_ground_joinable)(  #562 (line in Coconut source)
            (delete)(  #561 (line in Coconut source)
            (simplify)(thy))))))))  #560 (line in Coconut source)


        if _coconut_where_new_2 == thy:  #557 (line in Coconut source)
            return thy  #557 (line in Coconut source)
        try:  #557 (line in Coconut source)
            _coconut_tre_check_0 = complete is _coconut_recursive_func_0  #557 (line in Coconut source)
        except _coconut.NameError:  #557 (line in Coconut source)
            _coconut_tre_check_0 = False  #557 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #557 (line in Coconut source)
            (thy,) = (_coconut_where_new_2,)  #557 (line in Coconut source)
            continue  #557 (line in Coconut source)
        else:  #557 (line in Coconut source)
            return _coconut_tail_call_of(complete)(_coconut_where_new_2)  #557 (line in Coconut source)
        return None  #551 (line in Coconut source)

_coconut_recursive_func_0 = complete  #551 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #551 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def deduce(thy: Thy) -> Thy:  #570 (line in Coconut source)
    """
    deduce :: Thy -> Thy
    -- adds the critical pairs
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #575 (line in Coconut source)
        equations=_nub_sorted(  #576 (line in Coconut source)
            [*thy.equations, *filter(_coconut_partial(_keeps, thy), normalizedCriticalPairs(thy))]))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deduce)  #570 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def orient(thy: Thy) -> Thy:  #582 (line in Coconut source)
    """
    orient :: Thy -> Thy
    -- turns equations into rules, if one side is less than the other
    """  #586 (line in Coconut source)
    _coconut_where_oriented_0 = [(e, _as_rule(thy, e)) for e in thy.equations if _keeps(thy, e)]  #596 (line in Coconut source)


    return _coconut_tail_call_of(thy.updated)(  #587 (line in Coconut source)
        equations=[e for e, rule in _coconut_where_oriented_0 if rule is None],  #588 (line in Coconut source)
        rules=_nub_sorted([  #589 (line in Coconut source)
                *thy.rules,  #591 (line in Coconut source)
                *(canonicalizeRule(rule) for _, rule in _coconut_where_oriented_0 if rule is not None)]))  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(orient)  #582 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def _as_rule(thy: Thy, e: Equation) -> _coconut.typing.Optional[Equation]:  #599 (line in Coconut source)
    if thy.canReduceTo(*e):  #600 (line in Coconut source)
        return e  #600 (line in Coconut source)
    if thy.canReduceTo(*_flip(e)):  #601 (line in Coconut source)
        return _coconut_tail_call_of(_flip)(e)  #601 (line in Coconut source)
    return None  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_rule)  #599 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def delete(thy: Thy) -> Thy:  #606 (line in Coconut source)
    """
    delete :: Thy -> Thy
    -- leaves out equations with the same expression on both sides
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(equations=[e for e in thy.equations if e[0] != e[1]])  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #606 (line in Coconut source)


@_coconut_tco  #614 (line in Coconut source)
def _delete_ground_joinable(thy: Thy) -> Thy:  #614 (line in Coconut source)
    _coconut_where_rules_1 = _all_rules(thy)  #627 (line in Coconut source)


    return _coconut_tail_call_of(thy.updated)(  #615 (line in Coconut source)
        equations=[  #616 (line in Coconut source)
            e for e in thy.equations  #617 (line in Coconut source)
            if not _ground_joinable(  #618 (line in Coconut source)
                thy,  #619 (line in Coconut source)
                lambda head, nargs:  #620 (line in Coconut source)
                    [rule for rule in _coconut_where_rules_1(head, nargs) if rule != e and rule != _flip(e)],  #621 (line in Coconut source)
                *e)])  #623 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete_ground_joinable)  #614 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def simplify(thy: Thy) -> Thy:  #630 (line in Coconut source)
    """
    simplify :: Thy -> Thy
    -- rewrites the sides of equations
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #635 (line in Coconut source)
        equations=_nub_sorted(  #636 (line in Coconut source)
            (canonicalizeEqn(thy, (normalize(thy, x), normalize(thy, y)))  #637 (line in Coconut source)
            for x, y in thy.equations)))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #630 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def compose(thy: Thy) -> Thy:  #643 (line in Coconut source)
    """
    compose :: Thy -> Thy
    -- rewrites what rules give
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #648 (line in Coconut source)
        rules=_nub_sorted(  #649 (line in Coconut source)
            (canonicalizeRule((x, normalize(thy, y))) for x, y in thy.rules)))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #643 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def collapse(thy: Thy) -> Thy:  #655 (line in Coconut source)
    """
    collapse :: Thy -> Thy
    -- turns rules for what others rewrite back into equations
    """  #659 (line in Coconut source)
    _coconut_where_found_1 = [(rule, _collapsed(thy, rule)) for rule in thy.rules]  #666 (line in Coconut source)


    return _coconut_tail_call_of(thy.updated)(  #660 (line in Coconut source)
        equations=_nub_sorted(  #661 (line in Coconut source)
            [*thy.equations, *(e for _, collapsed in _coconut_where_found_1 for e in collapsed)]),  #662 (line in Coconut source)
        rules=[rule for rule, collapsed in _coconut_where_found_1 if not collapsed])  #664 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapse)  #655 (line in Coconut source)


def _collapsed(thy: Thy, rule: Equation) -> _coconut.typing.Sequence[Equation]:  #669 (line in Coconut source)
    return [canonicalizeEqn(thy, (e, rule[1]))  #670 (line in Coconut source)
        for other in thy.rules  #671 (line in Coconut source)
        if other[0].size <= rule[0].size  #672 (line in Coconut source)
        and other != rule  #673 (line in Coconut source)
        and (hasInstanceOf)(rule[0], other[0]) and  #674 (line in Coconut source)
        not (hasInstanceOf)(other[0], rule[0])  #675 (line in Coconut source)
        for e in reductions1(other, rule[0])]  #676 (line in Coconut source)


# Theories from equations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collapsed)  #669 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def theorize(equations: _coconut.typing.Sequence[Equation]) -> Thy:  #683 (line in Coconut source)
    """
    theorize :: [Equation] -> Thy
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(theorizeBy)(emptyThy.canReduceTo, equations)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(theorize)  #683 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def theorizeBy(canReduceTo: _coconut.typing.Callable[[Expr, Expr], bool], equations: _coconut.typing.Sequence[Equation]) -> Thy:  #690 (line in Coconut source)
    """
    theorizeBy :: (Expr -> Expr -> Bool) -> [Equation] -> Thy
    -- what follows from some equations
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of((finalize))(  #695 (line in Coconut source)
        (canonicalizeThyWith)([],  #698 (line in Coconut source)
        (complete)(  #697 (line in Coconut source)
        initialize(3, canReduceTo, equations))))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(theorizeBy)  #690 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def initialize(  #703 (line in Coconut source)
    closureLimit: int,  #704 (line in Coconut source)
    canReduceTo: _coconut.typing.Callable[[Expr, Expr], bool],  #705 (line in Coconut source)
    equations: _coconut.typing.Sequence[Equation]  #706 (line in Coconut source)
    ) -> Thy:  #707 (line in Coconut source)
    """
    initialize :: Int -> (Expr -> Expr -> Bool) -> [Equation] -> Thy
    -- a theory that isn't complete yet
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(emptyThy.updated)(  #712 (line in Coconut source)
        equations=_nub_sorted((canonicalizeEqn(emptyThy, e) for e in equations)),  #713 (line in Coconut source)
        keepE=keepMaxOf(equations),  #714 (line in Coconut source)
        canReduceTo=canReduceTo,  #715 (line in Coconut source)
        closureLimit=closureLimit)  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #703 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def defaultKeep(thy: Thy) -> Thy:  #720 (line in Coconut source)
    """
    defaultKeep :: Thy -> Thy
    """  #723 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(keepE=keepMaxOf([*thy.equations, *thy.rules]))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultKeep)  #720 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def finalize(thy: Thy) -> Thy:  #727 (line in Coconut source)
    """
    finalize :: Thy -> Thy
    -- without the equations that follow from the rest
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(discardRedundantEquations)(thy)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #727 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def discardRedundantEquations(thy: Thy) -> Thy:  #735 (line in Coconut source)
    """
    discardRedundantEquations :: Thy -> Thy
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #739 (line in Coconut source)
        equations=_needed(  #740 (line in Coconut source)
            lambda kept: thy.updated(equations=kept),  #741 (line in Coconut source)
            False, [],  #742 (line in Coconut source)
            _discard_later(  #744 (line in Coconut source)
                _is_instance_of_eqn, [  #745 (line in Coconut source)
                    *reversed(  #747 (line in Coconut source)
                        sorted(thy.equations, key=(lambda pair: pair[0].size + pair[1].size))),])))  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardRedundantEquations)  #735 (line in Coconut source)


@_coconut_tco  #756 (line in Coconut source)
def _discard_later(  #756 (line in Coconut source)
    redundant: _coconut.typing.Callable[[Equation, Equation], bool],  #757 (line in Coconut source)
    equations: _coconut.typing.Sequence[Equation]) -> _coconut.typing.Sequence[Equation]:  #758 (line in Coconut source)
    """Without those that an earlier one makes redundant."""  #760 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #761 (line in Coconut source)
        lambda kept, e: kept if any((redundant(e, k) for k in kept)) else [*kept, e],  #762 (line in Coconut source)
        equations, [])  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discard_later)  #756 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def _is_instance_of_eqn(e: Equation, pattern: Equation) -> bool:  #768 (line in Coconut source)
    if TYPE_CHECKING:  #768 (line in Coconut source)
        return ((hasCanonInstanceOf)(e[0], pattern[0]) and (hasCanonInstanceOf)(e[1], pattern[1]) or  #769 (line in Coconut source)
            (hasCanonInstanceOf)(e[0], pattern[1]) and (hasCanonInstanceOf)(e[1], pattern[0]))  #770 (line in Coconut source)
    else:  #768 (line in Coconut source)
        if (hasCanonInstanceOf)(e[0], pattern[0]):  #768 (line in Coconut source)
            _coconut_tail_operand_5 = (hasCanonInstanceOf)(e[1], pattern[1])  #768 (line in Coconut source)
            if _coconut_tail_operand_5:  #768 (line in Coconut source)
                return _coconut_tail_operand_5  #768 (line in Coconut source)
        _coconut_tail_operand_5 = (hasCanonInstanceOf)(e[0], pattern[1])  #768 (line in Coconut source)
        if not _coconut_tail_operand_5:  #768 (line in Coconut source)
            return _coconut_tail_operand_5  #768 (line in Coconut source)
        return _coconut_tail_call_of((hasCanonInstanceOf))(e[1], pattern[0])  #768 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_instance_of_eqn)  #768 (line in Coconut source)


if TYPE_CHECKING:  #774 (line in Coconut source)
    @_coconut_tco  #774 (line in Coconut source)
    def _needed(thy_with: _coconut.typing.Callable[[_coconut.typing.Sequence[Equation]], Thy], with_kept: bool, kept: _coconut.typing.Sequence[Equation], left: _coconut.typing.Sequence[Equation]) -> _coconut.typing.Sequence[Equation]:  #774 (line in Coconut source)
        """Those that don't follow from the rest (with those already kept too, or not)."""  #774 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #782 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and not _coconut.isinstance(left, (_coconut.str, _coconut.bytes)) and _coconut.len(left) == 0:  #782 (line in Coconut source)
            return kept  #782 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #783 (line in Coconut source)
        _coconut_case_item_1 = left  #783 (line in Coconut source)
        if _coconut.bool():  #783 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #783 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #783 (line in Coconut source)
            e = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #783 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_1)[1:]  #783 (line in Coconut source)
            return _needed(  #784 (line in Coconut source)
                thy_with,  #785 (line in Coconut source)
                with_kept, (  #786 (line in Coconut source)
                    kept if equivalent(thy_with([*kept, *rest] if with_kept else rest), *e)  #788 (line in Coconut source)
                    else [e, *kept]),  #789 (line in Coconut source)
                rest)  #791 (line in Coconut source)


        raise _coconut.NotImplementedError  #774 (line in Coconut source)
else:  #774 (line in Coconut source)
    @_coconut_tco  #774 (line in Coconut source)
    @_coconut_match_params('4 thy_with, with_kept, kept, left', {"thy_with": '_coconut.typing.Callable[[_coconut.typing.Sequence[Equation]], Thy]', "with_kept": 'bool', "kept": '_coconut.typing.Sequence[Equation]', "left": '_coconut.typing.Sequence[Equation]', "return": '_coconut.typing.Sequence[Equation]'})  #774 (line in Coconut source)
    def _needed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #774 (line in Coconut source)
        """Those that don't follow from the rest (with those already kept too, or not)."""  #774 (line in Coconut source)
        while True:  #774 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #774 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #774 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #774 (line in Coconut source)
            if not _coconut_match_check_2:  #782 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("kept" not in _coconut_match_kwargs):  #782 (line in Coconut source)
                    _coconut_match_set_name_kept = _coconut_match_args[2]  #782 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #782 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #782 (line in Coconut source)
                        if not _coconut_match_kwargs:  #782 (line in Coconut source)
                            _coconut_match_check_2 = True  #782 (line in Coconut source)
                if _coconut_match_check_2:  #782 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #782 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #782 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, kept, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #782 (line in Coconut source)

                    return kept  #782 (line in Coconut source)

            if not _coconut_match_check_2:  #783 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("thy_with" not in _coconut_match_kwargs) and ("with_kept" not in _coconut_match_kwargs) and ("kept" not in _coconut_match_kwargs):  #783 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[3]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)):  #783 (line in Coconut source)
                        _coconut_match_set_name_thy_with = _coconut_match_args[0]  #783 (line in Coconut source)
                        _coconut_match_set_name_with_kept = _coconut_match_args[1]  #783 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_args[2]  #783 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.list(_coconut_match_args[3]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[3]) is not _coconut.list else _coconut_match_args[3]  #783 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_15) >= 1:  #783 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_15[0]  #783 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[1:]  #783 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_16  #783 (line in Coconut source)
                            if not _coconut_match_kwargs:  #783 (line in Coconut source)
                                _coconut_match_check_2 = True  #783 (line in Coconut source)
                if _coconut_match_check_2:  #783 (line in Coconut source)
                    thy_with = _coconut_match_set_name_thy_with  #783 (line in Coconut source)
                    with_kept = _coconut_match_set_name_with_kept  #783 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #783 (line in Coconut source)
                    e = _coconut_match_set_name_e  #783 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #783 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[3], _coconut.str_like_types))):  #783 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(thy_with, with_kept, kept, [e, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #783 (line in Coconut source)

                    try:  #784 (line in Coconut source)
                        _coconut_tre_check_0 = _needed is _coconut_recursive_func_1  #784 (line in Coconut source)
                    except _coconut.NameError:  #784 (line in Coconut source)
                        _coconut_tre_check_0 = False  #784 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #784 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (thy_with, with_kept, (  #784 (line in Coconut source)
                                kept if equivalent(thy_with([*kept, *rest] if with_kept else rest), *e)  #788 (line in Coconut source)
                                else [e, *kept]), rest,), {}  #789 (line in Coconut source)
                        continue  #784 (line in Coconut source)
                    else:  #784 (line in Coconut source)
                        return _coconut_tail_call_of(_needed)(  #784 (line in Coconut source)
                            thy_with,  #785 (line in Coconut source)
                            with_kept, (  #786 (line in Coconut source)
                                kept if equivalent(thy_with([*kept, *rest] if with_kept else rest), *e)  #788 (line in Coconut source)
                                else [e, *kept]),  #789 (line in Coconut source)
                            rest)  #791 (line in Coconut source)




            if _coconut_match_check_2 is False:  #774 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _needed', _coconut_match_args, _coconut_match_kwargs)  #774 (line in Coconut source)
            return None  #774 (line in Coconut source)

    _coconut_recursive_func_1 = _needed  #774 (line in Coconut source)



@_coconut_tco  #795 (line in Coconut source)
def discardRedundantRulesByEquations(thy: Thy) -> Thy:  #795 (line in Coconut source)
    """
    discardRedundantRulesByEquations :: Thy -> Thy
    """  #798 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #799 (line in Coconut source)
        rules=_needed(  #800 (line in Coconut source)
            lambda kept: thy.updated(rules=kept), True, [], [*reversed(thy.rules),]))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discardRedundantRulesByEquations)  #795 (line in Coconut source)


@_coconut_tco  #806 (line in Coconut source)
def finalEquations(  #806 (line in Coconut source)
    shouldShow: _coconut.typing.Callable[[Equation], bool],  #807 (line in Coconut source)
    instances: Instances,  #808 (line in Coconut source)
    thy: Thy) -> _coconut.typing.Sequence[Equation]:  #809 (line in Coconut source)
    """
    finalEquations :: (Equation -> Bool) -> Instances -> Thy -> [Equation]
    -- the equations of a theory, without those that follow from others, and
    --  sorted by their types and how complex they are
    """  #815 (line in Coconut source)
    _coconut_where_final_0 = canonicalizeThyWith(  #820 (line in Coconut source)
        instances, discardRedundantRulesByEquations(finalize(thy)))  #821 (line in Coconut source)


    return _coconut_tail_call_of(sorted)(  #816 (line in Coconut source)
        filter(shouldShow, [*_coconut_where_final_0.rules, *map(_flip, _coconut_where_final_0.equations)]),  #817 (line in Coconut source)
        key=(lambda pair: (typeKey(typ(pair[0])), thy.sortKey(foldPair(pair)))))  #818 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalEquations)  #806 (line in Coconut source)


@_coconut_tco  #825 (line in Coconut source)
def doubleCheck(equal: _coconut.typing.Callable[[Expr, Expr], bool], thy: Thy) -> Thy:  #825 (line in Coconut source)
    """
    doubleCheck :: (Expr -> Expr -> Bool) -> Thy -> Thy
    -- leaves out what a test says isn't true, which goes into invalid
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(thy.updated)(  #830 (line in Coconut source)
        rules=[e for e in thy.rules if equal(*e)],  #831 (line in Coconut source)
        equations=[e for e in thy.equations if equal(*e)],  #832 (line in Coconut source)
        invalid=[e for e in [*thy.rules, *thy.equations] if not equal(*e)])  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleCheck)  #825 (line in Coconut source)


def commutativeOperators(thy: Thy) -> _coconut.typing.Sequence[Expr]:  #837 (line in Coconut source)
    """
    commutativeOperators :: Thy -> [Expr]
    """  #840 (line in Coconut source)
    return [x.head for x, y in thy.equations if _is_commutative(unfoldApp(x), unfoldApp(y))]  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeOperators)  #837 (line in Coconut source)


if TYPE_CHECKING:  #844 (line in Coconut source)
    def _is_commutative(left: _coconut.typing.Sequence[Expr], right: _coconut.typing.Sequence[Expr]) -> bool:  #844 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #846 (line in Coconut source)
        _coconut_case_item_2 = left  #846 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((right,)))  #846 (line in Coconut source)
        _coconut_case_item_3 = right  #846 (line in Coconut source)
        if _coconut.bool():  #846 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #846 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 3  #846 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #846 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 3  #846 (line in Coconut source)
            f = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            x = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            y = _coconut_case_item_2[2]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            g = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            z = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            w = _coconut_case_item_3[2]  # pyright: ignore[reportGeneralTypeIssues]  #846 (line in Coconut source)
            return isConst(f) and f == g and x.isVar and y.isVar and x != y and (x, y) == (w, z)  #847 (line in Coconut source)
        return False  #848 (line in Coconut source)


else:  #844 (line in Coconut source)
    @_coconut_match_params('2 left, right', {"left": '_coconut.typing.Sequence[Expr]', "right": '_coconut.typing.Sequence[Expr]', "return": 'bool'})  #844 (line in Coconut source)
    def _is_commutative(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #844 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #844 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #844 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #844 (line in Coconut source)
        if not _coconut_match_check_3:  #846 (line in Coconut source)
            if _coconut_match_args_len == 2:  #846 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #846 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #846 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 3) and ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 3):  #846 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_17[0]  #846 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[1]  #846 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_17[2]  #846 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_18[0]  #846 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_match_temp_18[1]  #846 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_18[2]  #846 (line in Coconut source)
                    if not _coconut_match_kwargs:  #846 (line in Coconut source)
                        _coconut_match_check_3 = True  #846 (line in Coconut source)
            if _coconut_match_check_3:  #846 (line in Coconut source)
                f = _coconut_match_set_name_f  #846 (line in Coconut source)
                x = _coconut_match_set_name_x  #846 (line in Coconut source)
                y = _coconut_match_set_name_y  #846 (line in Coconut source)
                g = _coconut_match_set_name_g  #846 (line in Coconut source)
                z = _coconut_match_set_name_z  #846 (line in Coconut source)
                w = _coconut_match_set_name_w  #846 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #846 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([f, x, y], [g, z, w])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #846 (line in Coconut source)

                return isConst(f) and f == g and x.isVar and y.isVar and x != y and (x, y) == (w, z)  #847 (line in Coconut source)

        if not _coconut_match_check_3:  #848 (line in Coconut source)
            if _coconut_match_args_len == 2:  #848 (line in Coconut source)
                if not _coconut_match_kwargs:  #848 (line in Coconut source)
                    _coconut_match_check_3 = True  #848 (line in Coconut source)
            if _coconut_match_check_3:  #848 (line in Coconut source)

                return False  #848 (line in Coconut source)



        if _coconut_match_check_3 is False:  #844 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_commutative', _coconut_match_args, _coconut_match_kwargs)  #844 (line in Coconut source)




def showThy(thy: Thy) -> str:  #851 (line in Coconut source)
    """
    showThy :: Thy -> String
    """  #854 (line in Coconut source)
    _coconut_where_canonical_0 = canonicalizeThyWith([], thy)  #859 (line in Coconut source)


    return (  #855 (line in Coconut source)
        ("rules:\n" + _shown(_coconut_where_canonical_0.rules) if _coconut_where_canonical_0.rules else "no rules.\n")  #856 (line in Coconut source)
        + ("equations:\n" + _shown(_coconut_where_canonical_0.equations) if _coconut_where_canonical_0.equations else ""))  #857 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showThy)  #851 (line in Coconut source)


def _shown(equations: _coconut.typing.Sequence[Equation]) -> str:  #862 (line in Coconut source)
    return "".join([f"{showExpr(x)} == {showExpr(y)}\n" for x, y in equations])  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #862 (line in Coconut source)


__all__ = [  #866 (line in Coconut source)
    "append",  #867 (line in Coconut source)
    "canonicalizeEqn",  #868 (line in Coconut source)
    "canonicalizeEqnWith",  #869 (line in Coconut source)
    "canonicalizeRule",  #870 (line in Coconut source)
    "canonicalizeRuleWith",  #871 (line in Coconut source)
    "canonicalizeThyWith",  #872 (line in Coconut source)
    "collapse",  #873 (line in Coconut source)
    "commutativeOperators",  #874 (line in Coconut source)
    "complete",  #875 (line in Coconut source)
    "compose",  #876 (line in Coconut source)
    "criticalPairs",  #877 (line in Coconut source)
    "deduce",  #878 (line in Coconut source)
    "defaultKeep",  #879 (line in Coconut source)
    "delete",  #880 (line in Coconut source)
    "discardRedundantEquations",  #881 (line in Coconut source)
    "discardRedundantRulesByEquations",  #882 (line in Coconut source)
    "doubleCheck",  #883 (line in Coconut source)
    "emptyThy",  #884 (line in Coconut source)
    "Equation",  #885 (line in Coconut source)
    "equivalent",  #886 (line in Coconut source)
    "equivalentInstance",  #887 (line in Coconut source)
    "finalEquations",  #888 (line in Coconut source)
    "finalize",  #889 (line in Coconut source)
    "groundJoinable",  #890 (line in Coconut source)
    "initialize",  #891 (line in Coconut source)
    "insert",  #892 (line in Coconut source)
    "isdisjoint",  #893 (line in Coconut source)
    "isNormal",  #894 (line in Coconut source)
    "isRootNormal",  #895 (line in Coconut source)
    "isRootNormalE",  #896 (line in Coconut source)
    "keepMaxOf",  #897 (line in Coconut source)
    "keepUpToLength",  #898 (line in Coconut source)
    "normalize",  #899 (line in Coconut source)
    "normalizedCriticalPairs",  #900 (line in Coconut source)
    "normalizeE",  #901 (line in Coconut source)
    "okThy",  #902 (line in Coconut source)
    "orient",  #903 (line in Coconut source)
    "reductions1",  #904 (line in Coconut source)
    "showThy",  #905 (line in Coconut source)
    "simplify",  #906 (line in Coconut source)
    "theorize",  #907 (line in Coconut source)
    "theorizeBy",  #908 (line in Coconut source)
    "Thy"]  #909 (line in Coconut source)
__all__.extend(_Order.__all__)  # NOQA (re-exported; pyright reads this form)  #911 (line in Coconut source)
