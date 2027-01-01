#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae6d8012

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Express/Canon.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Canon: the same names for variables in the order that they appear.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Data.Express.Core import Expr  #7 (line in Coconut source)
from prelude.Data.Express.Core import nubVars  #7 (line in Coconut source)
from prelude.Data.Express.Core import vars  #7 (line in Coconut source)
from prelude.Data.Express.Hole import fill  #8 (line in Coconut source)
from prelude.Data.Express.Hole import holes  #8 (line in Coconut source)
from prelude.Data.Express.Hole import isHole  #8 (line in Coconut source)
from prelude.Data.Express.Hole import varAsTypeOf  #8 (line in Coconut source)
from prelude.Data.Express.Instances import lookupNames  #9 (line in Coconut source)
from prelude.Data.Express.Map import substituteValues  #10 (line in Coconut source)
from prelude.Data.Express.Utils import variableNamesFromTemplate  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def canonicalizeWith(namesFor: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]], e: Expr) -> Expr:  #14 (line in Coconut source)
    """
    canonicalizeWith :: (Expr -> [String]) -> Expr -> Expr
    """  #17 (line in Coconut source)
    return _coconut_tail_call_of(substituteValues)(e, canonicalizationWith(namesFor, e))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeWith)  #14 (line in Coconut source)


def canonicalizationWith(  #21 (line in Coconut source)
    namesFor: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]],  #22 (line in Coconut source)
    e: Expr  #23 (line in Coconut source)
    ) -> T.Mapping[Expr, Expr]:  #24 (line in Coconut source)
    """
    canonicalizationWith :: (Expr -> [String]) -> Expr -> [(Expr,Expr)]
    -- each variable, and what it's called then
    """  #28 (line in Coconut source)
    return reduce(_coconut_partial(_name_next, namesFor), dict.fromkeys(vars(e)), {})  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizationWith)  #21 (line in Coconut source)


def _name_next(  #32 (line in Coconut source)
    namesFor: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]],  #33 (line in Coconut source)
    known: T.Mapping[Expr, Expr],  #34 (line in Coconut source)
    v: Expr  #35 (line in Coconut source)
    ) -> T.Mapping[Expr, Expr]:  #36 (line in Coconut source)
    _coconut_where_taken_0 = {e.head.name[1:] for e in known.values()}  #38 (line in Coconut source)
    _coconut_where_new_0 = next((n for n in namesFor(v) if n not in _coconut_where_taken_0))  #39 (line in Coconut source)


    return {**known, v: (varAsTypeOf)(_coconut_where_new_0, v)}  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_next)  #32 (line in Coconut source)


_names: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]] = _coconut_partial(lookupNames, [])  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def canonicalize(e: Expr) -> Expr:  #45 (line in Coconut source)
    """
    canonicalize :: Expr -> Expr
    -- with the names that its variables' types have: x + y for b + a
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(canonicalizeWith)(_names, e)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalize)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def canonicalization(e: Expr) -> T.Mapping[Expr, Expr]:  #53 (line in Coconut source)
    """
    canonicalization :: Expr -> [(Expr,Expr)]
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(canonicalizationWith)(_names, e)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalization)  #53 (line in Coconut source)


def isCanonicalWith(namesFor: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]], e: Expr) -> bool:  #60 (line in Coconut source)
    """
    isCanonicalWith :: (Expr -> [String]) -> Expr -> Bool
    """  #63 (line in Coconut source)
    return canonicalizeWith(namesFor, e) == e  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCanonicalWith)  #60 (line in Coconut source)


def isCanonical(e: Expr) -> bool:  #67 (line in Coconut source)
    """
    isCanonical :: Expr -> Bool
    """  #70 (line in Coconut source)
    return canonicalize(e) == e  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCanonical)  #67 (line in Coconut source)


def canonicalVariations(e: Expr) -> _coconut.typing.Sequence[Expr]:  #74 (line in Coconut source)
    """
    canonicalVariations :: Expr -> [Expr]
    -- every way to fill the holes with variables, the same ones or others:
    --  x + y and x + x for _ + _
    """  #79 (line in Coconut source)
    return [  #80 (line in Coconut source)
        _canonicalize_keeping(_named_vars(e), variation)  #81 (line in Coconut source)
        for variation in fastCanonicalVariations(e)]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalVariations)  #74 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def mostGeneralCanonicalVariation(e: Expr) -> Expr:  #86 (line in Coconut source)
    """
    mostGeneralCanonicalVariation :: Expr -> Expr
    -- with a variable of its own in each hole
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_canonicalize_keeping)(_named_vars(e), fastMostGeneralVariation(e))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mostGeneralCanonicalVariation)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def mostSpecificCanonicalVariation(e: Expr) -> Expr:  #94 (line in Coconut source)
    """
    mostSpecificCanonicalVariation :: Expr -> Expr
    -- with the same variable in all holes of a type
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_canonicalize_keeping)(_named_vars(e), fastMostSpecificVariation(e))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mostSpecificCanonicalVariation)  #94 (line in Coconut source)


def _new_names(e: Expr) -> _coconut.typing.Iterable[str]:  #102 (line in Coconut source)
    """Names for variables that an expression doesn't have."""  #103 (line in Coconut source)
    _coconut_where_taken_1 = {v.head.name[1:] for v in nubVars(e)}  #105 (line in Coconut source)


    return (n for n in variableNamesFromTemplate("x") if n not in _coconut_where_taken_1)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_names)  #102 (line in Coconut source)


def fastCanonicalVariations(e: Expr) -> _coconut.typing.Sequence[Expr]:  #108 (line in Coconut source)
    """
    fastCanonicalVariations :: Expr -> [Expr]
    -- as canonicalVariations, but the variables are called x, y, and z
    --  whatever their types
    """  #113 (line in Coconut source)
    _coconut_where_hs_0 = holes(e)  #121 (line in Coconut source)
    _coconut_where_same_0 = [h for h in _coconut_where_hs_0 if h.tp == _coconut_where_hs_0[0].tp]  #122 (line in Coconut source)


    return [e,] if not _coconut_where_hs_0 else [  #114 (line in Coconut source)
        variation  #115 (line in Coconut source)
        for filling in _fillings(  #116 (line in Coconut source)
            tuple(_coconut_iter_getitem(_new_names(e), _coconut.slice(None, len(_coconut_where_same_0)))), _coconut_where_same_0[0], 0, len(_coconut_where_same_0))  #117 (line in Coconut source)
        for variation in fastCanonicalVariations(fill(e, filling))]  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastCanonicalVariations)  #108 (line in Coconut source)


def _fillings(names: _coconut.typing.Sequence[str], h: Expr, used: int, left: int) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #125 (line in Coconut source)
    """Ways to fill this many holes of a type, where some variables are used already."""  #126 (line in Coconut source)
    return [[],] if left == 0 else [  #127 (line in Coconut source)
        [(varAsTypeOf)(names[n], h), *rest]  #128 (line in Coconut source)
        for n in [used, *range(used)]  #129 (line in Coconut source)
        for rest in _fillings(names, h, max(used, n + 1), left - 1)]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fillings)  #125 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def fastMostGeneralVariation(e: Expr) -> Expr:  #134 (line in Coconut source)
    """
    fastMostGeneralVariation :: Expr -> Expr
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(fill)(e, [(varAsTypeOf)(n, h) for n, h in zip(_new_names(e), holes(e))])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastMostGeneralVariation)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def fastMostSpecificVariation(e: Expr) -> Expr:  #141 (line in Coconut source)
    """
    fastMostSpecificVariation :: Expr -> Expr
    """  #144 (line in Coconut source)
    _coconut_where_name_0 = next(iter(_new_names(e)))  #146 (line in Coconut source)


    return _coconut_tail_call_of(fill)(e, [(varAsTypeOf)(_coconut_where_name_0, h) for h in holes(e)])  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastMostSpecificVariation)  #141 (line in Coconut source)


def _named_vars(e: Expr) -> _coconut.typing.Sequence[Expr]:  #149 (line in Coconut source)
    return [v for v in nubVars(e) if not isHole(v)]  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_vars)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _canonicalize_keeping(kept: _coconut.typing.Sequence[Expr], e: Expr) -> Expr:  #152 (line in Coconut source)
    """As canonicalize, but these variables keep their names."""  #153 (line in Coconut source)
    _coconut_where_taken_2 = {v.head.name[1:] for v in kept}  #160 (line in Coconut source)


    return _coconut_tail_call_of(canonicalizeWith)(  #154 (line in Coconut source)
        lambda v: [v.head.name[1:],] if v in kept else (  #155 (line in Coconut source)
            n for n in _names(v) if n not in _coconut_where_taken_2),  #156 (line in Coconut source)
        e)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonicalize_keeping)  #152 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "canonicalization",  #164 (line in Coconut source)
    "canonicalizationWith",  #165 (line in Coconut source)
    "canonicalize",  #166 (line in Coconut source)
    "canonicalizeWith",  #167 (line in Coconut source)
    "canonicalVariations",  #168 (line in Coconut source)
    "fastCanonicalVariations",  #169 (line in Coconut source)
    "fastMostGeneralVariation",  #170 (line in Coconut source)
    "fastMostSpecificVariation",  #171 (line in Coconut source)
    "isCanonical",  #172 (line in Coconut source)
    "isCanonicalWith",  #173 (line in Coconut source)
    "mostGeneralCanonicalVariation",  #174 (line in Coconut source)
    "mostSpecificCanonicalVariation"]  #175 (line in Coconut source)
