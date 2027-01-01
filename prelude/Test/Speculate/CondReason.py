#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cf5e006

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/Speculate/CondReason.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.CondReason: reasoning with conditional equations,
c ==> x == y.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Express import App  #8 (line in Coconut source)
from prelude.Data.Express import canonicalizeWith  #8 (line in Coconut source)
from prelude.Data.Express import Expr  #8 (line in Coconut source)
from prelude.Data.Express import lookupNames  #8 (line in Coconut source)
from prelude.Data.Express import matching  #8 (line in Coconut source)
from prelude.Data.Express import size  #8 (line in Coconut source)
from prelude.Data.Express import substituteValues  #8 (line in Coconut source)
from prelude.Data.Express import typ  #8 (line in Coconut source)
from prelude.Data.Express import val  #8 (line in Coconut source)
from prelude.Data.Express.Fold import foldPair  #19 (line in Coconut source)
from prelude.Data.Express.Fold import foldTrio  #19 (line in Coconut source)
from prelude.Data.Express.Fold import unfoldTrio  #19 (line in Coconut source)
from prelude.Data.Express.Instances import Instances  #20 (line in Coconut source)
from prelude.Data.Express.Match import Bindings  #21 (line in Coconut source)
from prelude.Data.Express.Utils import typeKey  #22 (line in Coconut source)
from prelude.Test.Speculate.Reason import _discard_later  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import equivalent  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import normalize  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import Thy  #23 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    Class = _coconut.TypeAliasType("Class", '(_coconut.typing.Tuple[Expr, _coconut.typing.Sequence[Expr]])')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Class = _coconut_type_alias('Class', '(_coconut.typing.Tuple[Expr, _coconut.typing.Sequence[Expr]])', _coconut.globals())  #31 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    CondEquation = _coconut.TypeAliasType("CondEquation", '(_coconut.typing.Tuple[Expr, Expr, Expr])')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    CondEquation = _coconut_type_alias('CondEquation', '(_coconut.typing.Tuple[Expr, Expr, Expr])', _coconut.globals())  #32 (line in Coconut source)

#: what each expression leads to
if TYPE_CHECKING:  #34 (line in Coconut source)
    Digraph = _coconut.TypeAliasType("Digraph", 'T.Mapping[Expr, _coconut.typing.Sequence[Expr]]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Digraph = _coconut_type_alias('Digraph', 'T.Mapping[Expr, _coconut.typing.Sequence[Expr]]', _coconut.globals())  #34 (line in Coconut source)



@_coconut_tco  #37 (line in Coconut source)
def narrow(good: _coconut.typing.Callable[[Expr], bool], graph: Digraph) -> _coconut.typing.Sequence[Expr]:  #37 (line in Coconut source)
    """
    narrow :: Eq a => (a -> Bool) -> Digraph a -> [a]
    -- the nodes for which something is true that aren't before others that it's true for,
    --  if it's also true for whatever comes before those
    """  #42 (line in Coconut source)
    _coconut_where_node_0, _coconut_where_after_0 = next(iter(graph.items()), (val(()), []))  #59 (line in Coconut source)


    if not graph:  #43 (line in Coconut source)
        return []  #43 (line in Coconut source)
    if not good(_coconut_where_node_0):  #44 (line in Coconut source)
        return _coconut_tail_call_of(narrow)(good, _without(graph, [_coconut_where_node_0, *_coconut_where_after_0]))  #44 (line in Coconut source)
    return further if (  #45 (line in Coconut source)
            further := narrow(good, _only(graph, [n for n in _coconut_where_after_0 if n != _coconut_where_node_0]))) else [  #46 (line in Coconut source)
            _coconut_where_node_0,  #49 (line in Coconut source)
            *narrow(  #50 (line in Coconut source)
                good,  #51 (line in Coconut source)
                _without(  #52 (line in Coconut source)
                    graph,  #53 (line in Coconut source)
                    [_coconut_where_node_0, *_coconut_where_after_0, *(n for n, ns in graph.items() if _coconut_where_node_0 in ns)]))]  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(narrow)  #37 (line in Coconut source)


def _without(graph: Digraph, nodes: _coconut.typing.Sequence[Expr]) -> Digraph:  #62 (line in Coconut source)
    return {n: ns for n, ns in graph.items() if n not in nodes}  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #62 (line in Coconut source)


def _only(graph: Digraph, nodes: _coconut.typing.Sequence[Expr]) -> Digraph:  #66 (line in Coconut source)
    return {n: ns for n, ns in graph.items() if n in nodes}  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #66 (line in Coconut source)


class Chy(_coconut.NamedTuple("Chy", [("cequations", '_coconut.typing.Sequence[CondEquation]'), ("cimplications", 'Digraph'), ("cclasses", '_coconut.typing.Sequence[Class]'), ("unThy", 'Thy')])):  #70 (line in Coconut source)
    """
    data Chy = Chy { cequations :: [(Expr,Expr,Expr)], … }
    -- conditional equations, which conditions imply which others, conditions
    --  that are equal to each other, and the theory that they're about
    """  #80 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('cequations', 'cimplications', 'cclasses', 'unThy')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        cequations: _coconut.typing.Sequence[CondEquation]  #70 (line in Coconut source)
        cimplications: Digraph  #70 (line in Coconut source)
        cclasses: _coconut.typing.Sequence[Class]  #70 (line in Coconut source)
        unThy: Thy  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cequations, cimplications, cclasses, unThy,) = _coconut.data_field_getters(4)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cequations', 'cimplications', 'cclasses', 'unThy'))  #70 (line in Coconut source)

def _implied_by(chy: Chy, condition: Expr) -> _coconut.typing.Sequence[Expr]:  #83 (line in Coconut source)
    """A condition, and all that it implies, each with what's equal to it."""  #84 (line in Coconut source)
    _coconut_where_implied_0 = chy.cimplications.get(condition, [])  #91 (line in Coconut source)


    return [  #85 (line in Coconut source)
        condition,  #86 (line in Coconut source)
        *_equal_to(chy, condition), *  #87 (line in Coconut source)
        _coconut_where_implied_0, *(e for c in _coconut_where_implied_0 for e in _equal_to(chy, c))]  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_implied_by)  #83 (line in Coconut source)


def _equal_to(chy: Chy, condition: Expr) -> _coconut.typing.Sequence[Expr]:  #94 (line in Coconut source)
    return next((es for e, es in chy.cclasses if e == condition), [])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equal_to)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def cnormalize(chy: Chy, condition: Expr, e: Expr) -> Expr:  #98 (line in Coconut source)
    """
    cnormalize :: Chy -> Expr -> Expr -> Expr
    -- rewrites an expression as far as it goes when a condition is true
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_normalized)(chy, _implied_by(chy, condition), e)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cnormalize)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _normalized(chy: Chy, conditions: _coconut.typing.Sequence[Expr], e: Expr) -> Expr:  #106 (line in Coconut source)
    while True:  #106 (line in Coconut source)
        _coconut_where_new_0 = next((  #109 (line in Coconut source)
                other  #111 (line in Coconut source)
                for condition in conditions  #112 (line in Coconut source)
                for c, before, after in chy.cequations  #113 (line in Coconut source)
                if (_coconut_where_known_0 := matching(condition, c)) is not None  #114 (line in Coconut source)
                for other in _reductions(_coconut_where_known_0, before, after, e)  #115 (line in Coconut source)
                if chy.unThy.canReduceTo(e, other)),  #116 (line in Coconut source)
            None)  #118 (line in Coconut source)


        if _coconut_where_new_0 is None:  #107 (line in Coconut source)
            return e  #107 (line in Coconut source)
        try:  #107 (line in Coconut source)
            _coconut_tre_check_0 = _normalized is _coconut_recursive_func_0  #107 (line in Coconut source)
        except _coconut.NameError:  #107 (line in Coconut source)
            _coconut_tre_check_0 = False  #107 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
            (chy, conditions, e,) = (chy, conditions, normalize(chy.unThy, _coconut_where_new_0),)  #107 (line in Coconut source)
            continue  #107 (line in Coconut source)
        else:  #107 (line in Coconut source)
            return _coconut_tail_call_of(_normalized)(chy, conditions, normalize(chy.unThy, _coconut_where_new_0))  #107 (line in Coconut source)
        return None  #106 (line in Coconut source)

_coconut_recursive_func_0 = _normalized  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #106 (line in Coconut source)


def _reductions(known: Bindings, before: Expr, after: Expr, e: Expr) -> _coconut.typing.Sequence[Expr]:  #122 (line in Coconut source)
    """What e is when this is used in one place, where some variables are known."""  #123 (line in Coconut source)
    _coconut_where_found_0 = matching(e, before, known)  #134 (line in Coconut source)


    return [] if before.size > e.size else [  #124 (line in Coconut source)
        *([] if _coconut_where_found_0 is None else [substituteValues(after, _coconut_where_found_0),]), *([  #125 (line in Coconut source)
                *(App(new, e.arg) for new in _reductions(known, before, after, e.func)),  #128 (line in Coconut source)
                *(App(e.func, new) for new in _reductions(known, before, after, e.arg))] if  #129 (line in Coconut source)
            (isinstance)(e, App) else [])]  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reductions)  #122 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def cequivalent(chy: Chy, condition: Expr, x: Expr, y: Expr) -> bool:  #137 (line in Coconut source)
    """
    cequivalent :: Chy -> Expr -> Expr -> Expr -> Bool
    -- whether two expressions are equal when a condition is true
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(equivalent)(  #142 (line in Coconut source)
        chy.unThy, cnormalize(chy, condition, x), cnormalize(chy, condition, y))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cequivalent)  #137 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def cinsert(equation: CondEquation, chy: Chy) -> Chy:  #147 (line in Coconut source)
    """
    cinsert :: (Expr,Expr,Expr) -> Chy -> Chy
    -- adds an equation, unless it follows from the others
    """  #151 (line in Coconut source)
    if cequivalent(chy, *equation):  #152 (line in Coconut source)
        return chy  #152 (line in Coconut source)
    return _coconut_tail_call_of(_discard_redundant)(  #152 (line in Coconut source)
        chy._replace(cequations=[*chy.cequations, equation]))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cinsert)  #147 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _discard_redundant(chy: Chy) -> Chy:  #157 (line in Coconut source)
    return _coconut_tail_call_of(chy._replace)(  #158 (line in Coconut source)
        cequations=_discard_later(  #159 (line in Coconut source)
            T.cast(T.Any, _coconut_partial(_is_instance, chy)),  #160 (line in Coconut source)
            T.cast(T.Any, _needed(chy, [], chy.cequations))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discard_redundant)  #157 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _needed(chy: Chy, kept: _coconut.typing.Sequence[CondEquation], left: _coconut.typing.Sequence[CondEquation]) -> _coconut.typing.Sequence[CondEquation]:  #166 (line in Coconut source)
        """Those that don't follow from the rest."""  #166 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #169 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and not _coconut.isinstance(left, (_coconut.str, _coconut.bytes)) and _coconut.len(left) == 0:  #169 (line in Coconut source)
            return kept  #169 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #170 (line in Coconut source)
        _coconut_case_item_0 = left  #170 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #170 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #170 (line in Coconut source)
            e = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #170 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_0)[1:]  #170 (line in Coconut source)
            return _needed(  #171 (line in Coconut source)
                chy,  #172 (line in Coconut source)
                kept if cequivalent(chy._replace(cequations=[*kept, *rest]), *e) else [  #173 (line in Coconut source)
                    *kept,  #174 (line in Coconut source)
                    e],  #175 (line in Coconut source)
                rest)  #177 (line in Coconut source)


        raise _coconut.NotImplementedError  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('3 chy, kept, left', {"chy": 'Chy', "kept": '_coconut.typing.Sequence[CondEquation]', "left": '_coconut.typing.Sequence[CondEquation]', "return": '_coconut.typing.Sequence[CondEquation]'})  #166 (line in Coconut source)
    def _needed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """Those that don't follow from the rest."""  #166 (line in Coconut source)
        while True:  #166 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
            if not _coconut_match_check_0:  #169 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("kept" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                    _coconut_match_set_name_kept = _coconut_match_args[1]  #169 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #169 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_0 = True  #169 (line in Coconut source)
                if _coconut_match_check_0:  #169 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #169 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #169 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, kept, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)

                    return kept  #169 (line in Coconut source)

            if not _coconut_match_check_0:  #170 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("chy" not in _coconut_match_kwargs) and ("kept" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #170 (line in Coconut source)
                        _coconut_match_set_name_chy = _coconut_match_args[0]  #170 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_args[1]  #170 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.list(_coconut_match_args[2]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #170 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) >= 1:  #170 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_1[0]  #170 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #170 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_2  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_0 = True  #170 (line in Coconut source)
                if _coconut_match_check_0:  #170 (line in Coconut source)
                    chy = _coconut_match_set_name_chy  #170 (line in Coconut source)
                    kept = _coconut_match_set_name_kept  #170 (line in Coconut source)
                    e = _coconut_match_set_name_e  #170 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #170 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #170 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(chy, kept, [e, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                    try:  #171 (line in Coconut source)
                        _coconut_tre_check_0 = _needed is _coconut_recursive_func_1  #171 (line in Coconut source)
                    except _coconut.NameError:  #171 (line in Coconut source)
                        _coconut_tre_check_0 = False  #171 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #171 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (chy,  #171 (line in Coconut source)
                            kept if cequivalent(chy._replace(cequations=[*kept, *rest]), *e) else [*kept, e], rest,), {}  #173 (line in Coconut source)
                        continue  #171 (line in Coconut source)
                    else:  #171 (line in Coconut source)
                        return _coconut_tail_call_of(_needed)(  #171 (line in Coconut source)
                            chy,  #172 (line in Coconut source)
                            kept if cequivalent(chy._replace(cequations=[*kept, *rest]), *e) else [  #173 (line in Coconut source)
                                *kept,  #174 (line in Coconut source)
                                e],  #175 (line in Coconut source)
                            rest)  #177 (line in Coconut source)




            if _coconut_match_check_0 is False:  #166 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _needed', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)
            return None  #166 (line in Coconut source)

    _coconut_recursive_func_1 = _needed  #166 (line in Coconut source)



@_coconut_tco  #181 (line in Coconut source)
def _is_instance(chy: Chy, e: CondEquation, pattern: CondEquation) -> bool:  #181 (line in Coconut source)
    """Whether it has another's form, and a condition that's equal to that one's."""  #182 (line in Coconut source)
    _coconut_where_found_1 = matching(foldPair(e[1:]), foldPair(pattern[1:]))  #186 (line in Coconut source)


    if not (_coconut_where_found_1 is not None):  #183 (line in Coconut source)
        return False  #183 (line in Coconut source)
    return _coconut_tail_call_of(equivalent)(  #183 (line in Coconut source)
        chy.unThy, substituteValues(pattern[0], _coconut_where_found_1), e[0])  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_instance)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def cfinalize(chy: Chy) -> Chy:  #189 (line in Coconut source)
    """
    cfinalize :: Chy -> Chy
    -- adds the equations for smaller conditions that imply those of others,
    --  if they say more
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(chy._replace)(  #195 (line in Coconut source)
        cequations=[  #196 (line in Coconut source)
            new for equation in chy.cequations  #197 (line in Coconut source)
            for new in [equation, *_smaller_conditions(chy, equation)]])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfinalize)  #189 (line in Coconut source)


def _smaller_conditions(chy: Chy, equation: CondEquation) -> _coconut.typing.Sequence[CondEquation]:  #203 (line in Coconut source)
    _coconut_where_condition_0, _coconut_where_x_0, _coconut_where_y_0 = equation  #212 (line in Coconut source)
    _coconut_where_others_0 = chy._replace(cequations=[e for e in chy.cequations if e != equation])  #213 (line in Coconut source)


    return [  #204 (line in Coconut source)
        (c, cnormalize(_coconut_where_others_0, c, _coconut_where_x_0), cnormalize(_coconut_where_others_0, c, _coconut_where_y_0))  #205 (line in Coconut source)
        for c, implied in chy.cimplications.items()  #206 (line in Coconut source)
        if _coconut_where_condition_0 in implied  #207 (line in Coconut source)
        and size(c) < size(_coconut_where_condition_0)  #208 (line in Coconut source)
        and c != val(False)  #209 (line in Coconut source)
        and not cequivalent(_coconut_where_others_0, c, _coconut_where_x_0, _coconut_where_y_0)]  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smaller_conditions)  #203 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def canonicalizeCEqnWith(  #216 (line in Coconut source)
    thy: Thy,  #217 (line in Coconut source)
    instances: Instances,  #218 (line in Coconut source)
    equation: CondEquation  #219 (line in Coconut source)
    ) -> CondEquation:  #220 (line in Coconut source)
    """
    canonicalizeCEqnWith :: (Expr -> Expr -> Ordering) -> Instances -> (Expr,Expr,Expr) -> (Expr,Expr,Expr)
    -- with the greater side first, and the usual names for its variables
    """  #224 (line in Coconut source)
    _coconut_where_greater_0, _coconut_where_lesser_0 = (  #230 (line in Coconut source)
        equation[1:][::-1] if thy.sortKey(equation[1]) < thy.sortKey(equation[2])  #231 (line in Coconut source)
        else equation[1:])  #232 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #225 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #225 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #225 (line in Coconut source)
            _coconut_match_set_name_condition = _coconut.unmatched  #225 (line in Coconut source)
            y = _coconut.unmatched  #229 (line in Coconut source)
            x = _coconut.unmatched  #229 (line in Coconut source)
            condition = _coconut.unmatched  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, x, condition))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #225 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 3)):  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, x, condition))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #225 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_3[1]  #225 (line in Coconut source)
        _coconut_match_set_name_condition = _coconut_match_temp_3[2]  #225 (line in Coconut source)
        if _coconut_match_kwargs:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, x, condition))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
        y = _coconut_match_set_name_y  #225 (line in Coconut source)
        x = _coconut_match_set_name_x  #225 (line in Coconut source)
        condition = _coconut_match_set_name_condition  #225 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #225 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, x, condition))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)
        return (condition, x, y)  #229 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(unfoldTrio(  #225 (line in Coconut source)
        canonicalizeWith(  #226 (line in Coconut source)
            _coconut_partial(lookupNames, instances), foldTrio((_coconut_where_lesser_0, _coconut_where_greater_0, equation[0])))))  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeCEqnWith)  #216 (line in Coconut source)


def finalCondEquations(shouldShow: _coconut.typing.Callable[[CondEquation], bool], chy: Chy) -> _coconut.typing.Sequence[CondEquation]:  #236 (line in Coconut source)
    """
    finalCondEquations :: ((Expr,Expr,Expr) -> Bool) -> Chy -> [(Expr,Expr,Expr)]
    """  #239 (line in Coconut source)
    return sorted(  #240 (line in Coconut source)
        filter(shouldShow, cfinalize(chy).cequations),  #241 (line in Coconut source)
        key=(lambda equation: typeKey(typ(equation[1]))))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalCondEquations)  #236 (line in Coconut source)


__all__ = [  #246 (line in Coconut source)
    "canonicalizeCEqnWith",  #247 (line in Coconut source)
    "cequivalent",  #248 (line in Coconut source)
    "cfinalize",  #249 (line in Coconut source)
    "Chy",  #250 (line in Coconut source)
    "cinsert",  #251 (line in Coconut source)
    "Class",  #252 (line in Coconut source)
    "cnormalize",  #253 (line in Coconut source)
    "CondEquation",  #254 (line in Coconut source)
    "Digraph",  #255 (line in Coconut source)
    "finalCondEquations",  #256 (line in Coconut source)
    "narrow"]  #257 (line in Coconut source)
