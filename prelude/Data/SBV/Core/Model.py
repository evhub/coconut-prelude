#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44bbb533

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Core/Model.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Core.Model: what there is to do with symbolic values: conditions, comparisons of anything
that holds them, choices, divisions, bits, arrays, and functions that aren't known.

The operators are Haskell's, except that == and the others also work as they are. All of Coconut's
own operators have the same precedence, lower than that of ==, so a few more parentheses are needed
than in Haskell: (x .> 3) .&& (y .== x + 1), or (x > 3) & (y == x + 1).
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



import itertools as _itertools  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction  #12 (line in Coconut source)

from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import ArrayModel  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import choose  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import compared  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import construct  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import FALSE  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import field_of  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import isSymbolic  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import lifted  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literal  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import made_with  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import sameAs  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBVTypeError  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import TRUE  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variable  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import symbolicKind  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import ArrayOf  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import constructors  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KArray  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KFunction  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KTuple  #35 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #35 (line in Coconut source)
from prelude.typevars import TypeForm  #48 (line in Coconut source)

# Conditions:


sTrue: SBool = TRUE  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
sFalse: SBool = FALSE  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    Condition = _coconut.TypeAliasType("Condition", '_coconut.typing.Union[SBool, bool]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Condition = _coconut_type_alias('Condition', '_coconut.typing.Union[SBool, bool]', _coconut.globals())  #57 (line in Coconut source)



@_coconut_tco  #60 (line in Coconut source)
def condition(x: Condition) -> SBool:  #60 (line in Coconut source)
    """A condition that's symbolic, or may be known."""  #61 (line in Coconut source)
    if (isinstance)(x, SBV):  #62 (line in Coconut source)
        return x  #62 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KBool(), x)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condition)  #60 (line in Coconut source)


def sNot(x: Condition) -> SBool:  #65 (line in Coconut source)
    """
    sNot :: SBool -> SBool
    """  #68 (line in Coconut source)
    return ~condition(x)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sNot)  #65 (line in Coconut source)


def sAnd(xs: _coconut.typing.Iterable[Condition]) -> SBool:  #72 (line in Coconut source)
    """
    sAnd :: [SBool] -> SBool
    """  #75 (line in Coconut source)
    return reduce((_coconut.operator.and_), map(condition, xs), TRUE)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sAnd)  #72 (line in Coconut source)


def sOr(xs: _coconut.typing.Iterable[Condition]) -> SBool:  #79 (line in Coconut source)
    """
    sOr :: [SBool] -> SBool
    """  #82 (line in Coconut source)
    return reduce((_coconut.operator.or_), map(condition, xs), FALSE)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sOr)  #79 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def sAny(pred: _coconut.typing.Callable[[_coconut_typevar_A_0], Condition], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> SBool:  #86 (line in Coconut source)
    """
    sAny :: (a -> SBool) -> [a] -> SBool
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(sOr)(map(pred, xs))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sAny)  #86 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def sAll(pred: _coconut.typing.Callable[[_coconut_typevar_A_1], Condition], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> SBool:  #93 (line in Coconut source)
    """
    sAll :: (a -> SBool) -> [a] -> SBool
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(sAnd)(map(pred, xs))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sAll)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def fromBool(x: bool) -> SBool:  #100 (line in Coconut source)
    """
    fromBool :: Bool -> SBool
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KBool(), x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBool)  #100 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def oneIf(tp: TypeForm[_coconut_typevar_A_2], x: Condition) -> SBV[_coconut_typevar_A_2]:  #107 (line in Coconut source)
    """
    oneIf :: (Ord a, Num a, SymVal a) => SBool -> SBV a
    -- 1 if something is true, and 0 otherwise. The type of the number comes first
    """  #111 (line in Coconut source)
    _coconut_where_kind_0 = kindOfType(tp)  #113 (line in Coconut source)




    return _coconut_tail_call_of(choose)(condition(x), literalOf(_coconut_where_kind_0, 1), literalOf(_coconut_where_kind_0, 0))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneIf)  #107 (line in Coconut source)


def _coconut_op_U2e_U26_U26(x: Condition, y: Condition):  #119 (line in Coconut source)
    """
    (.&&) :: SBool -> SBool -> SBool
    """  #122 (line in Coconut source)
    return condition(x) & condition(y)  #123 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26)  #119 (line in Coconut source)


def _coconut_op_U2e_U7c_U7c(x: Condition, y: Condition):  #129 (line in Coconut source)
    """
    (.||) :: SBool -> SBool -> SBool
    """  #132 (line in Coconut source)
    return condition(x) | condition(y)  #133 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c)  #129 (line in Coconut source)


def _coconut_op_U2e_U3c_U2b_U3e(x: Condition, y: Condition):  #139 (line in Coconut source)
    """
    (.<+>) :: SBool -> SBool -> SBool
    -- exclusive or
    """  #143 (line in Coconut source)
    return condition(x) ^ condition(y)  #144 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U2b_U3e)  #139 (line in Coconut source)


def _coconut_op_U2e_U7e_U26(x: Condition, y: Condition):  #150 (line in Coconut source)
    """
    (.~&) :: SBool -> SBool -> SBool
    """  #153 (line in Coconut source)
    return ~(condition(x) & condition(y))  #154 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e_U26)  #150 (line in Coconut source)


def _coconut_op_U2e_U7e_U7c(x: Condition, y: Condition):  #160 (line in Coconut source)
    """
    (.~|) :: SBool -> SBool -> SBool
    """  #163 (line in Coconut source)
    return ~(condition(x) | condition(y))  #164 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e_U7c)  #160 (line in Coconut source)


def _coconut_op_U2e_U3d_U3e(x: Condition, y: Condition):  #170 (line in Coconut source)
    """
    (.=>) :: SBool -> SBool -> SBool
    """  #173 (line in Coconut source)
    return ~condition(x) | condition(y)  #174 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3e)  #170 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _coconut_op_U2e_U3c_U3d_U3e(x: Condition, y: Condition):  #180 (line in Coconut source)
    """
    (.<=>) :: SBool -> SBool -> SBool
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(sameAs)(condition(x), condition(y))  #184 (line in Coconut source)


# Comparisons of anything that holds symbolic values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U3d_U3e)  #180 (line in Coconut source)


def _parts(x: T.Any) -> _coconut.typing.Optional[T.List[T.Any]]:  #190 (line in Coconut source)
    """What's in something that holds symbolic values."""  #191 (line in Coconut source)
    return (  #192 (line in Coconut source)
        list(x.values())  #193 (line in Coconut source)
        if (_coconut.isinstance)(x, dict)  #194 (line in Coconut source)
        else list(x)  #195 (line in Coconut source)
        if (_coconut.isinstance)(x, (tuple, list))  #196 (line in Coconut source)
        else None)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #190 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def sEqual(x: T.Any, y: T.Any) -> SBool:  #201 (line in Coconut source)
    """
    (.==) :: EqSymbolic a => a -> a -> SBool
    -- Haskell's .== as a function: whether symbolic values are equal, or lists, tuples, or values
    --  of data types that hold them
    """  #206 (line in Coconut source)
    _coconut_where_parts_0 = _parts(x)  #214 (line in Coconut source)
    _coconut_where_others_0 = _parts(y)  #215 (line in Coconut source)


    if (isinstance)(x, SBV):  #209 (line in Coconut source)
        return x == y  #209 (line in Coconut source)
    if (isinstance)(y, SBV):  #209 (line in Coconut source)
        return y == x  #209 (line in Coconut source)
    if _coconut_where_parts_0 is None or _coconut_where_others_0 is None:  #210 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(KBool(), x == y)  #210 (line in Coconut source)
    if type(x) is not type(y) or len(_coconut_where_parts_0) != len(_coconut_where_others_0):  #211 (line in Coconut source)
        return FALSE  #211 (line in Coconut source)
    return _coconut_tail_call_of(sAnd)(map(sEqual, _coconut_where_parts_0, _coconut_where_others_0))  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sEqual)  #201 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _before(strict: bool, x: T.Any, y: T.Any) -> SBool:  #218 (line in Coconut source)
    """x < y, or x <= y if it's not strict, in lexicographic order."""  #219 (line in Coconut source)
    _coconut_where_parts_1 = _parts(x)  #234 (line in Coconut source)
    _coconut_where_others_1 = _parts(y)  #235 (line in Coconut source)




    if (isinstance)(x, SBV):  #221 (line in Coconut source)
        return _coconut_tail_call_of(compared)("<" if strict else "<=", x, lifted(x.kind, y))  #221 (line in Coconut source)
    if (isinstance)(y, SBV):  #222 (line in Coconut source)
        return _coconut_tail_call_of(compared)(  #222 (line in Coconut source)
                "<" if strict else "<=", lifted(y.kind, x), y)  #223 (line in Coconut source)
    if _coconut_where_parts_1 is None or _coconut_where_others_1 is None:  #225 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(  #225 (line in Coconut source)
                KBool(), x < y if strict else x <= y)  #226 (line in Coconut source)
    if not _coconut_where_parts_1:  #228 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(KBool(), bool(_coconut_where_others_1) or not strict)  #228 (line in Coconut source)
    return FALSE if not _coconut_where_others_1 else _before(True, _coconut_where_parts_1[0], _coconut_where_others_1[0]) | (  #229 (line in Coconut source)
            sEqual(_coconut_where_parts_1[0], _coconut_where_others_1[0]) & _before(strict, _coconut_where_parts_1[1:], _coconut_where_others_1[1:]))  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #218 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _coconut_op_U2e_U3d_U3d(x: T.Any, y: T.Any):  #241 (line in Coconut source)
    """
    (.==) :: EqSymbolic a => a -> a -> SBool
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(sEqual)(x, y)  #245 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3d)  #241 (line in Coconut source)


def _coconut_op_U2e_U2f_U3d(x: T.Any, y: T.Any):  #251 (line in Coconut source)
    """
    (./=) :: EqSymbolic a => a -> a -> SBool
    """  #254 (line in Coconut source)
    return ~sEqual(x, y)  #255 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U3d)  #251 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _coconut_op_U2e_U3d_U3d_U3d(x: T.Any, y: T.Any):  #261 (line in Coconut source)
    """
    (.===) :: EqSymbolic a => a -> a -> SBool
    -- whether two values are the same object, which only differs from .== for floating point
    --  numbers: NaN is the same as itself, and 0 isn't the same as -0
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_strongly_equal)(x, y)  #267 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3d_U3d)  #261 (line in Coconut source)


def _coconut_op_U2e_U2f_U3d_U3d(x: T.Any, y: T.Any):  #273 (line in Coconut source)
    """
    (./==) :: EqSymbolic a => a -> a -> SBool
    """  #276 (line in Coconut source)
    return ~_strongly_equal(x, y)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U3d_U3d)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def _strongly_equal(x: T.Any, y: T.Any) -> SBool:  #280 (line in Coconut source)
    if (isinstance)(x, SBV):  #281 (line in Coconut source)
        return _coconut_tail_call_of(sameAs)(x, lifted(x.kind, y))  #281 (line in Coconut source)
    return _coconut_tail_call_of(sEqual)(x, y)  #281 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strongly_equal)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _coconut_op_U2e_U3c(x: T.Any, y: T.Any):  #287 (line in Coconut source)
    """
    (.<) :: OrdSymbolic a => a -> a -> SBool
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_before)(True, x, y)  #291 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c)  #287 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _coconut_op_U2e_U3c_U3d(x: T.Any, y: T.Any):  #297 (line in Coconut source)
    """
    (.<=) :: OrdSymbolic a => a -> a -> SBool
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_before)(False, x, y)  #301 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U3d)  #297 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _coconut_op_U2e_U3e(x: T.Any, y: T.Any):  #307 (line in Coconut source)
    """
    (.>) :: OrdSymbolic a => a -> a -> SBool
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_before)(True, y, x)  #311 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e)  #307 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _coconut_op_U2e_U3e_U3d(x: T.Any, y: T.Any):  #317 (line in Coconut source)
    """
    (.>=) :: OrdSymbolic a => a -> a -> SBool
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_before)(False, y, x)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U3d)  #317 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def smin(x: _coconut_typevar_A_3, y: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #324 (line in Coconut source)
    """
    smin :: OrdSymbolic a => a -> a -> a
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(ite)(_before(False, x, y), x, y)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smin)  #324 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def smax(x: _coconut_typevar_A_4, y: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #331 (line in Coconut source)
    """
    smax :: OrdSymbolic a => a -> a -> a
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(ite)(_before(False, x, y), y, x)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smax)  #331 (line in Coconut source)


def inRange(x: T.Any, bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> SBool:  #338 (line in Coconut source)
    """
    inRange :: OrdSymbolic a => a -> (a, a) -> SBool
    """  #341 (line in Coconut source)
    return _before(False, bounds[0], x) & _before(False, x, bounds[1])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def distinct(xs: _coconut.typing.Iterable[T.Any]) -> SBool:  #345 (line in Coconut source)
    """
    distinct :: EqSymbolic a => [a] -> SBool
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(sAnd)((~sEqual(x, y) for x, y in _itertools.combinations(xs, 2)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def distinctExcept(xs: _coconut.typing.Iterable[T.Any], ignored: _coconut.typing.Sequence[T.Any]) -> SBool:  #352 (line in Coconut source)
    """
    distinctExcept :: EqSymbolic a => [a] -> [a] -> SBool
    -- whether all elements that aren't among the ignored ones differ
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(sAnd)(  #357 (line in Coconut source)
        (~sEqual(x, y) | sOr(map(_coconut_partial(sEqual, x), ignored))  #358 (line in Coconut source)
        for x, y in _itertools.combinations(xs, 2)))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctExcept)  #352 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def allEqual(xs: _coconut.typing.Sequence[T.Any]) -> SBool:  #363 (line in Coconut source)
    """
    allEqual :: EqSymbolic a => [a] -> SBool
    """  #366 (line in Coconut source)
    if xs:  #367 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)(map(_coconut_partial(sEqual, xs[0]), xs[1:]))  #367 (line in Coconut source)
    return TRUE  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allEqual)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def sElem(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> SBool:  #370 (line in Coconut source)
    """
    sElem :: EqSymbolic a => a -> [a] -> SBool
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(sOr)(map(_coconut_partial(sEqual, x), xs))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sElem)  #370 (line in Coconut source)


def sNotElem(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> SBool:  #377 (line in Coconut source)
    """
    sNotElem :: EqSymbolic a => a -> [a] -> SBool
    """  #380 (line in Coconut source)
    return ~sElem(x, xs)  #381 (line in Coconut source)


# Choices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sNotElem)  #377 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def symbolicMerge(test: SBool, yes: T.Any, no: T.Any) -> T.Any:  #387 (line in Coconut source)
    """
    symbolicMerge :: Mergeable a => Bool -> SBool -> a -> a -> a
    -- anything that holds symbolic values, chosen between one by one; functions are chosen between
    --  when they're called. A type of your own can have a method __symbolicMerge__(self, test, no)
    """  #392 (line in Coconut source)
    if yes is no:  #393 (line in Coconut source)
        return yes  #394 (line in Coconut source)
    if (isinstance)(yes, SBV) or (isinstance)(no, SBV):  #395 (line in Coconut source)
        kind = T.cast(T.Any, yes if (isinstance)(yes, SBV) else no).kind  #396 (line in Coconut source)
        return _coconut_tail_call_of(choose)(test, lifted(kind, yes), lifted(kind, no))  #397 (line in Coconut source)
    if type(yes) is not type(no):  #398 (line in Coconut source)
        raise SBVTypeError(f"can't choose between {yes!r} and {no!r}")  #399 (line in Coconut source)
    if hasattr(yes, "__symbolicMerge__"):  #400 (line in Coconut source)
        return _coconut_tail_call_of(yes.__symbolicMerge__)(test, no)  #401 (line in Coconut source)
    if callable(yes) and not (_coconut.isinstance)(yes, tuple):  #402 (line in Coconut source)
        return lambda *args: symbolicMerge(test, yes(*args), no(*args))  #403 (line in Coconut source)
    if (_coconut.isinstance)(yes, dict) and yes.keys() == no.keys():  #404 (line in Coconut source)
        return _coconut_tail_call_of(type(yes))(  #405 (line in Coconut source)
            {key: symbolicMerge(test, x, no[key]) for key, x in yes.items()})  #406 (line in Coconut source)
    if (_coconut.isinstance)(yes, (list, tuple)) and len(yes) == len(no):  #408 (line in Coconut source)
        merged = [symbolicMerge(test, x, y) for x, y in zip(yes, no)]  #409 (line in Coconut source)
        if type(yes) in (list, tuple):  #410 (line in Coconut source)
            return _coconut_tail_call_of(type(yes))(merged)  #410 (line in Coconut source)
        return _coconut_tail_call_of(type(yes))(*merged)  #410 (line in Coconut source)
    if (_coconut.isinstance)(yes, (list, tuple, dict)):  #411 (line in Coconut source)
        raise SBVTypeError(  #412 (line in Coconut source)
            f"can't choose between values of different sizes: {yes!r} and {no!r}")  #413 (line in Coconut source)
    if type(yes) is type(no) and yes == no:  #415 (line in Coconut source)
        return yes  #415 (line in Coconut source)
    return _coconut_tail_call_of(symbolicMerge)(  #415 (line in Coconut source)
        test, literal(yes), literal(no))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbolicMerge)  #387 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def ite(test: Condition, yes: _coconut_typevar_A_5, no: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #420 (line in Coconut source)
    """
    ite :: Mergeable a => SBool -> a -> a -> a
    -- if, for conditions that aren't known: also for lists, tuples, data types, and functions of
    --  symbolic values
    """  #425 (line in Coconut source)
    sure = condition(test)  #426 (line in Coconut source)
    if sure.op != "literal":  #429 (line in Coconut source)
        return _coconut_tail_call_of(symbolicMerge)(sure, yes, no)  #428 (line in Coconut source)
    return yes if sure.info else no  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ite)  #420 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def iteLazy(test: Condition, yes: _coconut.typing.Callable[[], _coconut_typevar_A_6], no: _coconut.typing.Callable[[], _coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #436 (line in Coconut source)
    """
    iteLazy :: Mergeable a => SBool -> a -> a -> a
    -- the same, but if the condition is known, only what's needed is worked out: the branches are
    --  functions without arguments
    """  #441 (line in Coconut source)
    sure = condition(test)  #442 (line in Coconut source)
    if sure.op != "literal":  #445 (line in Coconut source)
        return _coconut_tail_call_of(symbolicMerge)(sure, yes(), no())  #444 (line in Coconut source)
    if sure.info:  #447 (line in Coconut source)
        return _coconut_tail_call_of(yes)()  #447 (line in Coconut source)
    return _coconut_tail_call_of(no)()  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iteLazy)  #436 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #452 (line in Coconut source)

def select(xs: _coconut.typing.Sequence[_coconut_typevar_A_7], otherwise: _coconut_typevar_A_7, index: _coconut.typing.Union[SBV[T.Any], int]) -> _coconut_typevar_A_7:  #452 (line in Coconut source)
    """
    select :: (Mergeable a, Ord b, SymVal b, Num b) => [a] -> a -> SBV b -> a
    -- an element by an index that isn't known, or something else if there's none
    """  #456 (line in Coconut source)
    return reduce(  #457 (line in Coconut source)
        lambda rest, item: ite(sEqual(index, item[0]), item[1], rest), [  #458 (line in Coconut source)
            (i, x) for i, x in enumerate(xs)  #460 (line in Coconut source)
            if (_coconut.isinstance)(index, int) or not (isinstance)(index.kind, KBounded)  #461 (line in Coconut source)
            or i < 2**(index.kind.size - int(index.kind.signed))  #462 (line in Coconut source)
        ][::-1],  #463 (line in Coconut source)
        otherwise)  #464 (line in Coconut source)


# Data types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #452 (line in Coconut source)


def _number_of(kind: Kind, con: T.Any) -> int:  #471 (line in Coconut source)
    found = [i for i, known in enumerate(constructors(kind)) if known.make is con]  #472 (line in Coconut source)
    if not found:  #473 (line in Coconut source)
        raise SBVTypeError(f"{con!r} isn't a constructor of {kind}")  #474 (line in Coconut source)
    return found[0]  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_of)  #471 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def sMake(tp: TypeForm[_coconut_typevar_A_8], con: T.Any, *args: T.Any) -> SBV[_coconut_typevar_A_8]:  #478 (line in Coconut source)
    """
    A value of a data type, from one of its constructors and symbolic fields, for which Haskell's
    mkSymbolic makes functions: sMake(Maybe[int], Just, x).
    """  #482 (line in Coconut source)
    _coconut_where_kind_1 = kindOfType(tp)  #491 (line in Coconut source)
    _coconut_where_number_0 = _number_of(_coconut_where_kind_1, con)  #492 (line in Coconut source)


    return _coconut_tail_call_of(construct)(  #483 (line in Coconut source)
        _coconut_where_kind_1, _coconut_where_number_0, [  #485 (line in Coconut source)
            lifted(field, x)  #487 (line in Coconut source)
            for (_, field), x in zip(constructors(_coconut_where_kind_1)[_coconut_where_number_0].fields, args)])  #488 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sMake)  #478 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def sIs(con: T.Any, x: SBV[T.Any]) -> SBool:  #495 (line in Coconut source)
    """
    Whether a value was made with a constructor, such as Haskell's isJust for Just.
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(made_with)(x, _number_of(x.kind, con))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sIs)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def sGet(con: T.Any, name: _coconut.typing.Union[str, int], x: SBV[T.Any]) -> SBV[T.Any]:  #502 (line in Coconut source)
    """
    A field of a value, by its name or number, such as Haskell's getJust_1. It could be anything if
    the value was made with another constructor.
    """  #506 (line in Coconut source)
    _coconut_where_number_1 = _number_of(x.kind, con)  #512 (line in Coconut source)


    return _coconut_tail_call_of(field_of)(  #507 (line in Coconut source)
        x, _coconut_where_number_1, name if (_coconut.isinstance)(name, int) else [  #508 (line in Coconut source)
            field for field, _ in constructors(x.kind)[_coconut_where_number_1].fields  #509 (line in Coconut source)
        ].index(name))  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sGet)  #502 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #515 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def sCase(  #515 (line in Coconut source)
    x: SBV[T.Any],  #516 (line in Coconut source)
    cases: T.Mapping[T.Any, _coconut.typing.Callable[..., _coconut_typevar_A_9]],  #517 (line in Coconut source)
    otherwise: _coconut.typing.Optional[(_coconut.typing.Callable[[], _coconut_typevar_A_9])]=None) -> _coconut_typevar_A_9:  #518 (line in Coconut source)
    """
    What the function for a value's constructor gives for its fields, like Haskell's [sCase|...|]:
    sCase(m, {Nothing: () => 0, Just: n => n + 1}).
    """  #523 (line in Coconut source)
    cons = constructors(x.kind)  #524 (line in Coconut source)
    missing = [con.name for con in cons if con.make not in cases]  #525 (line in Coconut source)
    if missing and otherwise is None:  #526 (line in Coconut source)
        raise SBVTypeError(f"there's no case for {', '.join(missing)}")  #527 (line in Coconut source)
    branches: T.List[(_coconut.typing.Tuple[SBool, (_coconut.typing.Callable[[], _coconut_typevar_A_9])])] = [  #528 (line in Coconut source)
        (made_with(x, i), _coconut_partial(_apply, cases[con.make], x, i, len(con.fields)))  #529 (line in Coconut source)
        for i, con in enumerate(cons) if con.make in cases]  #530 (line in Coconut source)
    (first, last) = (  #532 (line in Coconut source)
        (branches, otherwise) if missing else (branches[:-1], branches[-1][1]))  #533 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #535 (line in Coconut source)
        lambda rest, branch: (lambda: iteLazy(branch[0], branch[1], rest)),  #536 (line in Coconut source)
        first[::-1],  #537 (line in Coconut source)
        T.cast(T.Any, last))  #538 (line in Coconut source)
        )()  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sCase)  #515 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def _apply(func: T.Any, x: SBV[T.Any], con: int, size: int) -> T.Any:  #542 (line in Coconut source)
    return _coconut_tail_call_of(func)(*(field_of(x, con, i) for i in range(size)))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #542 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def tuple_(*xs: SBV[T.Any]) -> SBV[T.Any]:  #546 (line in Coconut source)
    """
    tuple :: (SBV a, SBV b) -> SBV (a, b)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(construct)(KTuple(tuple((x.kind for x in xs))), 0, xs)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tuple_)  #546 (line in Coconut source)


def untuple(x: SBV[T.Any]) -> T.Tuple[SBV[T.Any], ...]:  #553 (line in Coconut source)
    """
    untuple :: STuple a b -> (SBV a, SBV b)
    """  #556 (line in Coconut source)
    return tuple((field_of(x, 0, i) for i in range(len(T.cast(KTuple, x.kind).parts))))  #557 (line in Coconut source)


# Divisions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untuple)  #553 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #563 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def sQuotRem(x: SBV[_coconut_typevar_A_10], other: _coconut.typing.Union[SBV[_coconut_typevar_A_10], _coconut_typevar_A_10]) -> (_coconut.typing.Tuple[SBV[_coconut_typevar_A_10], SBV[_coconut_typevar_A_10]]):  #563 (line in Coconut source)
    """
    sQuotRem :: SDivisible a => a -> a -> (a, a)
    -- division that's rounded toward 0. Dividing x by 0 gives (0, x), as with the others
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(x, lifted(x.kind, other), down=False)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sQuotRem)  #563 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #571 (line in Coconut source)

@_coconut_tco  #575 (line in Coconut source)
def sDivMod(x: SBV[_coconut_typevar_A_11], other: _coconut.typing.Union[SBV[_coconut_typevar_A_11], _coconut_typevar_A_11]) -> (_coconut.typing.Tuple[SBV[_coconut_typevar_A_11], SBV[_coconut_typevar_A_11]]):  #571 (line in Coconut source)
    """
    sDivMod :: SDivisible a => a -> a -> (a, a)
    -- division that's rounded down
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(x, lifted(x.kind, other), down=True)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDivMod)  #571 (line in Coconut source)


if TYPE_CHECKING:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    def _divided(x: SBV[T.Any], y: SBV[T.Any], down: bool) -> (_coconut.typing.Tuple[SBV[T.Any], SBV[T.Any]]):  #579 (line in Coconut source)

        if x.kind == KUnbounded():  #581 (line in Coconut source)
            _coconut_where_q_0 = make("ediv", None, (x, y), x.kind)  #584 (line in Coconut source)
            _coconut_where_r_0 = make("emod", None, (x, y), x.kind)  #585 (line in Coconut source)
            # (the remainder has to have the sign of the divisor, or of what's divided)
            _coconut_where_both_0 = ~(_coconut_where_r_0 == 0) & (y < 0 if down else x < 0) & ~(y == 0)  #587 (line in Coconut source)
            _coconut_where_shift_0 = (  #588 (line in Coconut source)
                literalOf(x.kind, -1)  #589 (line in Coconut source)
                if down  #590 (line in Coconut source)
                else ite(y < 0, literalOf(x.kind, -1), literalOf(x.kind, 1)))  #591 (line in Coconut source)
            return (ite(_coconut_where_both_0, (_coconut_where_q_0 + _coconut_where_shift_0, _coconut_where_r_0 - _coconut_where_shift_0 * y), (_coconut_where_q_0, _coconut_where_r_0)))  #582 (line in Coconut source)

        if (isinstance)(x.kind, KBounded):  #593 (line in Coconut source)
            _coconut_where_q_1 = make("quot", None, (x, y), x.kind)  #599 (line in Coconut source)
            _coconut_where_r_1 = make("rem", None, (x, y), x.kind)  #600 (line in Coconut source)
            return ite(  #593 (line in Coconut source)
                y == 0,  #594 (line in Coconut source)
                (literalOf(x.kind, 0), x),  #595 (line in Coconut source)
                ite(~(_coconut_where_r_1 == 0) & ((_coconut_where_r_1 < 0) ^ (y < 0)), (_coconut_where_q_1 - 1, _coconut_where_r_1 + y), (_coconut_where_q_1, _coconut_where_r_1))  #596 (line in Coconut source)
                if down and x.kind.signed else (_coconut_where_q_1, _coconut_where_r_1))  #597 (line in Coconut source)

        return error(  #601 (line in Coconut source)
            f"{symbolicKind(x.kind)} values have no division with a remainder")  #602 (line in Coconut source)


else:  #579 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    @_coconut_match_params('0 x, y, down', {"x": 'SBV[T.Any]', "y": 'SBV[T.Any]', "down": 'bool', "return": '(_coconut.typing.Tuple[SBV[T.Any], SBV[T.Any]])'})  #579 (line in Coconut source)
    def _divided(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #579 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #579 (line in Coconut source)
        if not _coconut_match_check_0:  #581 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("down" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #581 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #581 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("down")  #581 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #581 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #581 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_2  #581 (line in Coconut source)
                if not _coconut_match_kwargs:  #581 (line in Coconut source)
                    _coconut_match_check_0 = True  #581 (line in Coconut source)
            if _coconut_match_check_0:  #581 (line in Coconut source)
                x = _coconut_match_set_name_x  #581 (line in Coconut source)
                y = _coconut_match_set_name_y  #581 (line in Coconut source)
                down = _coconut_match_set_name_down  #581 (line in Coconut source)
                if x.kind == KUnbounded():  #581 (line in Coconut source)

                    _coconut_where_q_0 = make("ediv", None, (x, y), x.kind)  #584 (line in Coconut source)
                    _coconut_where_r_0 = make("emod", None, (x, y), x.kind)  #585 (line in Coconut source)

                    _coconut_where_both_0 = ~(_coconut_where_r_0 == 0) & (y < 0 if down else x < 0) & ~(y == 0)  #587 (line in Coconut source)
                    _coconut_where_shift_0 = (literalOf(x.kind, -1)  #589 (line in Coconut source)
                        if down  #590 (line in Coconut source)
                        else ite(y < 0, literalOf(x.kind, -1), literalOf(x.kind, 1)))  #591 (line in Coconut source)
                    return _coconut_tail_call_of(ite)(_coconut_where_both_0, (_coconut_where_q_0 + _coconut_where_shift_0, _coconut_where_r_0 - _coconut_where_shift_0 * y), (_coconut_where_q_0, _coconut_where_r_0))  #582 (line in Coconut source)

                else:  #581 (line in Coconut source)
                    _coconut_match_check_0 = False  #581 (line in Coconut source)

        if not _coconut_match_check_0:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("down" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #593 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #593 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("down")  #593 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #593 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4  #593 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_5  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_0 = True  #593 (line in Coconut source)
            if _coconut_match_check_0:  #593 (line in Coconut source)
                x = _coconut_match_set_name_x  #593 (line in Coconut source)
                y = _coconut_match_set_name_y  #593 (line in Coconut source)
                down = _coconut_match_set_name_down  #593 (line in Coconut source)
                if (isinstance)(x.kind, KBounded):  #593 (line in Coconut source)

                    _coconut_where_q_1 = make("quot", None, (x, y), x.kind)  #599 (line in Coconut source)
                    _coconut_where_r_1 = make("rem", None, (x, y), x.kind)  #600 (line in Coconut source)
                    return _coconut_tail_call_of(ite)(  #593 (line in Coconut source)
                        y == 0,  #594 (line in Coconut source)
                        (literalOf(x.kind, 0), x),  #595 (line in Coconut source)
                        ite(~(_coconut_where_r_1 == 0) & ((_coconut_where_r_1 < 0) ^ (y < 0)), (_coconut_where_q_1 - 1, _coconut_where_r_1 + y), (_coconut_where_q_1, _coconut_where_r_1))  #596 (line in Coconut source)
                        if down and x.kind.signed else (_coconut_where_q_1, _coconut_where_r_1))  #597 (line in Coconut source)

                else:  #593 (line in Coconut source)
                    _coconut_match_check_0 = False  #593 (line in Coconut source)

        if not _coconut_match_check_0:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #601 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #601 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #601 (line in Coconut source)
                if not _coconut_match_kwargs:  #601 (line in Coconut source)
                    _coconut_match_check_0 = True  #601 (line in Coconut source)
            if _coconut_match_check_0:  #601 (line in Coconut source)
                x = _coconut_match_set_name_x  #601 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #601 (line in Coconut source)
                    f"{symbolicKind(x.kind)} values have no division with a remainder")  #602 (line in Coconut source)



        if _coconut_match_check_0 is False:  #579 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _divided', _coconut_match_args, _coconut_match_kwargs)  #579 (line in Coconut source)




_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #606 (line in Coconut source)

def sQuot(x: SBV[_coconut_typevar_A_12], y: _coconut.typing.Union[SBV[_coconut_typevar_A_12], _coconut_typevar_A_12]) -> SBV[_coconut_typevar_A_12]:  #606 (line in Coconut source)
    """
    sQuot :: SDivisible a => a -> a -> a
    """  #609 (line in Coconut source)
    return sQuotRem(x, y)[0]  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sQuot)  #606 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #613 (line in Coconut source)

def sRem(x: SBV[_coconut_typevar_A_13], y: _coconut.typing.Union[SBV[_coconut_typevar_A_13], _coconut_typevar_A_13]) -> SBV[_coconut_typevar_A_13]:  #613 (line in Coconut source)
    """
    sRem :: SDivisible a => a -> a -> a
    """  #616 (line in Coconut source)
    return sQuotRem(x, y)[1]  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRem)  #613 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #620 (line in Coconut source)

def sDiv(x: SBV[_coconut_typevar_A_14], y: _coconut.typing.Union[SBV[_coconut_typevar_A_14], _coconut_typevar_A_14]) -> SBV[_coconut_typevar_A_14]:  #620 (line in Coconut source)
    """
    sDiv :: SDivisible a => a -> a -> a
    """  #623 (line in Coconut source)
    return sDivMod(x, y)[0]  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDiv)  #620 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #627 (line in Coconut source)

def sMod(x: SBV[_coconut_typevar_A_15], y: _coconut.typing.Union[SBV[_coconut_typevar_A_15], _coconut_typevar_A_15]) -> SBV[_coconut_typevar_A_15]:  #627 (line in Coconut source)
    """
    sMod :: SDivisible a => a -> a -> a
    """  #630 (line in Coconut source)
    return sDivMod(x, y)[1]  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sMod)  #627 (line in Coconut source)


def sEDivMod(x: SBV[int], other: _coconut.typing.Union[SBV[int], int]) -> (_coconut.typing.Tuple[SBV[int], SBV[int]]):  #634 (line in Coconut source)
    """
    sEDivMod :: SInteger -> SInteger -> (SInteger, SInteger)
    -- division whose remainder is never negative
    """  #638 (line in Coconut source)
    _coconut_where_y_0 = lifted(x.kind, other)  #640 (line in Coconut source)


    return (make("ediv", None, (x, _coconut_where_y_0), x.kind), make("emod", None, (x, _coconut_where_y_0), x.kind))  #639 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sEDivMod)  #634 (line in Coconut source)


def sEDiv(x: SBV[int], y: _coconut.typing.Union[SBV[int], int]) -> SBV[int]:  #643 (line in Coconut source)
    """
    sEDiv :: SInteger -> SInteger -> SInteger
    """  #646 (line in Coconut source)
    return sEDivMod(x, y)[0]  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sEDiv)  #643 (line in Coconut source)


def sEMod(x: SBV[int], y: _coconut.typing.Union[SBV[int], int]) -> SBV[int]:  #650 (line in Coconut source)
    """
    sEMod :: SInteger -> SInteger -> SInteger
    """  #653 (line in Coconut source)
    return sEDivMod(x, y)[1]  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sEMod)  #650 (line in Coconut source)


def sDivides(n: int, x: SBV[int]) -> SBool:  #657 (line in Coconut source)
    """
    sDivides :: Integer -> SInteger -> SBool
    """  #660 (line in Coconut source)
    return sEMod(x, n) == 0  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sDivides)  #657 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #664 (line in Coconut source)

def sPow(x: SBV[_coconut_typevar_A_16], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_16]:  #664 (line in Coconut source)
    """
    (.^) :: (Mergeable b, Num b, SIntegral e) => b -> SBV e -> b
    -- a power, whose exponent can be a word that isn't known
    """  #668 (line in Coconut source)
    one = literalOf(x.kind, 1)  #669 (line in Coconut source)
    if (isinstance)(n, SBV) and n.op != "literal":  #670 (line in Coconut source)
        if not (isinstance)(n.kind, KBounded) or n.kind.signed:  #671 (line in Coconut source)
            raise SBVTypeError(  #672 (line in Coconut source)
                "only words without a sign can be exponents that aren't known")  #673 (line in Coconut source)
        return reduce(  #675 (line in Coconut source)
            lambda result, bit: result * result * ite(bit, x, one),  #676 (line in Coconut source)
            blastBE(n),  #677 (line in Coconut source)
            one)  #678 (line in Coconut source)
    return reduce((_coconut.operator.mul), [x,] * int(n.info if (isinstance)(n, SBV) else n), one)  #680 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(sPow)  #664 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _coconut_op_U2e_U5e(x: SBV[T.Any], n: T.Any):  #686 (line in Coconut source)
    """
    (.^) :: (Mergeable b, Num b, SIntegral e) => b -> SBV e -> b
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(sPow)(x, n)  #690 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U5e)  #686 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #696 (line in Coconut source)

@_coconut_tco  #700 (line in Coconut source)
def sFromIntegral(tp: TypeForm[_coconut_typevar_A_17], x: SBV[T.Any]) -> SBV[_coconut_typevar_A_17]:  #696 (line in Coconut source)
    """
    sFromIntegral :: (Integral a, SymVal a, Num b, SymVal b) => SBV a -> SBV b
    -- a number of another type, which wraps around if it doesn't fit. The type comes first
    """  #700 (line in Coconut source)
    if kindOfType(tp) != x.kind:  #701 (line in Coconut source)
        return _coconut_tail_call_of(make)("convert", None, (x,), kindOfType(tp))  #701 (line in Coconut source)
    return x  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFromIntegral)  #696 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def sRealToSInteger(x: SBV[Fraction]) -> SBV[int]:  #704 (line in Coconut source)
    """
    sRealToSInteger :: SReal -> SInteger
    -- rounded down
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(make)("convert", None, (x,), KUnbounded())  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRealToSInteger)  #704 (line in Coconut source)


def sRealToSIntegerCeiling(x: SBV[Fraction]) -> SBV[int]:  #712 (line in Coconut source)
    """
    sRealToSIntegerCeiling :: SReal -> SInteger
    """  #715 (line in Coconut source)
    return -sRealToSInteger(-x)  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRealToSIntegerCeiling)  #712 (line in Coconut source)


@_coconut_tco  #719 (line in Coconut source)
def sRealToSIntegerTruncate(x: SBV[Fraction]) -> SBV[int]:  #719 (line in Coconut source)
    """
    sRealToSIntegerTruncate :: SReal -> SInteger
    """  #722 (line in Coconut source)
    return _coconut_tail_call_of(ite)(x < 0, sRealToSIntegerCeiling(x), sRealToSInteger(x))  #723 (line in Coconut source)


# Bits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRealToSIntegerTruncate)  #719 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def _word(x: SBV[T.Any]) -> KBounded:  #729 (line in Coconut source)
    if (isinstance)(x.kind, KBounded):  #731 (line in Coconut source)
        return x.kind  #731 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{symbolicKind(x.kind)} values have no bits")  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #729 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def _shifted(op: str, x: SBV[T.Any], n: _coconut.typing.Union[SBV[T.Any], int], far: SBV[T.Any]) -> SBV[T.Any]:  #736 (line in Coconut source)
    """A shift, by any kind of number. Numbers that are negative don't shift at all."""  #737 (line in Coconut source)
    size = _word(x).size  #738 (line in Coconut source)
    amount = n if (isinstance)(n, SBV) else literalOf(KUnbounded(), n)  #739 (line in Coconut source)
    by = make("convert", None, (amount,), x.kind) if amount.kind != x.kind else amount  #740 (line in Coconut source)
    if _holds(amount.kind, size):  #743 (line in Coconut source)
        return _coconut_tail_call_of(ite)(  #741 (line in Coconut source)
            amount < 0, x, ite(amount >= size, far, make(op, None, (x, by), x.kind)))  #742 (line in Coconut source)
    return _coconut_tail_call_of(ite)(amount < 0, x, make(op, None, (x, by), x.kind))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #736 (line in Coconut source)


def _holds(kind: Kind, n: int) -> bool:  #746 (line in Coconut source)
    """Whether a kind has room for a number."""  #747 (line in Coconut source)
    return not (isinstance)(kind, KBounded) or n < 2**(kind.size - int(kind.signed))  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #746 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #751 (line in Coconut source)

@_coconut_tco  #754 (line in Coconut source)
def sShiftLeft(x: SBV[_coconut_typevar_A_18], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_18]:  #751 (line in Coconut source)
    """
    sShiftLeft :: (SFiniteBits a, SIntegral b) => SBV a -> SBV b -> SBV a
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(_shifted)("shl", x, n, literalOf(x.kind, 0))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sShiftLeft)  #751 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #758 (line in Coconut source)

@_coconut_tco  #762 (line in Coconut source)
def sShiftRight(x: SBV[_coconut_typevar_A_19], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_19]:  #758 (line in Coconut source)
    """
    sShiftRight :: (SFiniteBits a, SIntegral b) => SBV a -> SBV b -> SBV a
    -- a number with a sign keeps it
    """  #762 (line in Coconut source)
    return _coconut_tail_call_of(_shifted)("shr", x, n, (  #763 (line in Coconut source)
        ite(x < 0, literalOf(x.kind, -1), literalOf(x.kind, 0)) if _word(x).signed  #764 (line in Coconut source)
        else literalOf(x.kind, 0)))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sShiftRight)  #758 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #769 (line in Coconut source)

@_coconut_tco  #773 (line in Coconut source)
def sSignedShiftArithRight(x: SBV[_coconut_typevar_A_20], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_20]:  #769 (line in Coconut source)
    """
    sSignedShiftArithRight :: (SFiniteBits a, SIntegral b) => SBV a -> SBV b -> SBV a
    -- what comes in from the left is the highest bit, even if the number has no sign
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(ite)(msb(x), ~sShiftRight(~x, n), sShiftRight(x, n))  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sSignedShiftArithRight)  #769 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #777 (line in Coconut source)

@_coconut_tco  #780 (line in Coconut source)
def rotateL(x: SBV[_coconut_typevar_A_21], n: int) -> SBV[_coconut_typevar_A_21]:  #777 (line in Coconut source)
    """
    rotateL :: Bits a => a -> Int -> a
    """  #780 (line in Coconut source)
    if n % _word(x).size:  #781 (line in Coconut source)
        return _coconut_tail_call_of(make)("rotate", n % _word(x).size, (x,), x.kind)  #781 (line in Coconut source)
    return x  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateL)  #777 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #784 (line in Coconut source)

@_coconut_tco  #787 (line in Coconut source)
def rotateR(x: SBV[_coconut_typevar_A_22], n: int) -> SBV[_coconut_typevar_A_22]:  #784 (line in Coconut source)
    """
    rotateR :: Bits a => a -> Int -> a
    """  #787 (line in Coconut source)
    return _coconut_tail_call_of(rotateL)(x, -n)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateR)  #784 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #791 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def sRotateLeft(x: SBV[_coconut_typevar_A_23], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_23]:  #791 (line in Coconut source)
    """
    sRotateLeft :: (SIntegral a, SIntegral b) => SBV a -> SBV b -> SBV a
    """  #794 (line in Coconut source)
    _coconut_where_size_0 = _word(x).size  #798 (line in Coconut source)


    if (_coconut.isinstance)(n, int):  #795 (line in Coconut source)
        return _coconut_tail_call_of(rotateL)(x, n)  #795 (line in Coconut source)
    return _coconut_tail_call_of(select)(  #795 (line in Coconut source)
        [rotateL(x, i) for i in range(_coconut_where_size_0)], x, _modulo(n, _coconut_where_size_0))  #796 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRotateLeft)  #791 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #801 (line in Coconut source)

@_coconut_tco  #804 (line in Coconut source)
def sRotateRight(x: SBV[_coconut_typevar_A_24], n: _coconut.typing.Union[SBV[T.Any], int]) -> SBV[_coconut_typevar_A_24]:  #801 (line in Coconut source)
    """
    sRotateRight :: (SIntegral a, SIntegral b) => SBV a -> SBV b -> SBV a
    """  #804 (line in Coconut source)
    _coconut_where_size_1 = _word(x).size  #808 (line in Coconut source)


    if (_coconut.isinstance)(n, int):  #805 (line in Coconut source)
        return _coconut_tail_call_of(rotateR)(x, n)  #805 (line in Coconut source)
    return _coconut_tail_call_of(select)(  #805 (line in Coconut source)
        [rotateR(x, i) for i in range(_coconut_where_size_1)], x, _modulo(n, _coconut_where_size_1))  #806 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRotateRight)  #801 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def _modulo(n: SBV[T.Any], size: int) -> SBV[T.Any]:  #811 (line in Coconut source)
    if _holds(n.kind, size):  #812 (line in Coconut source)
        return _coconut_tail_call_of(sMod)(n, size)  #812 (line in Coconut source)
    return n  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modulo)  #811 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def bvExtract(high: int, low: int, x: SBV[T.Any]) -> SBV[T.Any]:  #815 (line in Coconut source)
    """
    bvExtract :: proxy i -> proxy j -> SBV (bv n) -> SBV (bv (i - j + 1))
    -- the bits from one to another, both of which are included
    """  #819 (line in Coconut source)
    _coconut_where_kind_2 = _word(x)  #821 (line in Coconut source)


    return _coconut_tail_call_of(make)("extract", (high, low), (x,), KBounded(_coconut_where_kind_2.signed, high - low + 1))  #820 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvExtract)  #815 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def bvConcat(x: SBV[T.Any], y: SBV[T.Any]) -> SBV[T.Any]:  #824 (line in Coconut source)
    """
    (#) :: SBV (bv n) -> SBV (bv m) -> SBV (bv (n + m))
    -- the bits of one word, and then those of another
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(make)("join", None, (x, y), KBounded(_word(x).signed, _word(x).size + _word(y).size))  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvConcat)  #824 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def zeroExtend(size: int, x: SBV[T.Any]) -> SBV[T.Any]:  #832 (line in Coconut source)
    """
    zeroExtend :: SBV (bv n) -> SBV (bv m)
    -- a word with more bits, that many in all
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(bvConcat)(literalOf(KBounded(_word(x).signed, size - _word(x).size), 0), x)  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroExtend)  #832 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def signExtend(size: int, x: SBV[T.Any]) -> SBV[T.Any]:  #840 (line in Coconut source)
    """
    signExtend :: SBV (bv n) -> SBV (bv m)
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(make)("convert", None, (  #844 (line in Coconut source)
        make("convert", None, (x,), KBounded(True, _word(x).size)) if not _word(  #845 (line in Coconut source)
            x  #846 (line in Coconut source)
        ).signed else x,)  #847 (line in Coconut source)
        , KBounded(_word(x).signed, size))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signExtend)  #840 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def bvDrop(n: int, x: SBV[T.Any]) -> SBV[T.Any]:  #851 (line in Coconut source)
    """
    bvDrop :: proxy i -> SBV (bv n) -> SBV (bv (n - i))
    -- without the highest bits
    """  #855 (line in Coconut source)
    return _coconut_tail_call_of(bvExtract)(_word(x).size - n - 1, 0, x)  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvDrop)  #851 (line in Coconut source)


@_coconut_tco  #859 (line in Coconut source)
def bvTake(n: int, x: SBV[T.Any]) -> SBV[T.Any]:  #859 (line in Coconut source)
    """
    bvTake :: proxy i -> SBV (bv n) -> SBV (bv i)
    -- only the highest bits
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(bvExtract)(_word(x).size - 1, _word(x).size - n, x)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvTake)  #859 (line in Coconut source)


def sTestBit(x: SBV[T.Any], i: int) -> SBool:  #867 (line in Coconut source)
    """
    sTestBit :: SBV a -> Int -> SBool
    """  #870 (line in Coconut source)
    return make("extract", (i, i), (x,), KBounded(False, 1)) == 1  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sTestBit)  #867 (line in Coconut source)


def sExtractBits(x: SBV[T.Any], places: _coconut.typing.Iterable[int]) -> T.List[SBool]:  #874 (line in Coconut source)
    """
    sExtractBits :: SBV a -> [Int] -> [SBool]
    """  #877 (line in Coconut source)
    return list(_coconut.map(_coconut_partial(sTestBit, x), places))  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sExtractBits)  #874 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def blastLE(x: SBV[T.Any]) -> T.List[SBool]:  #881 (line in Coconut source)
    """
    blastLE :: SBV a -> [SBool]
    -- all the bits, from the lowest
    """  #885 (line in Coconut source)
    return _coconut_tail_call_of(sExtractBits)(x, range(_word(x).size))  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blastLE)  #881 (line in Coconut source)


def blastBE(x: SBV[T.Any]) -> T.List[SBool]:  #889 (line in Coconut source)
    """
    blastBE :: SBV a -> [SBool]
    """  #892 (line in Coconut source)
    return blastLE(x)[::-1]  #893 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blastBE)  #889 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #896 (line in Coconut source)

@_coconut_tco  #900 (line in Coconut source)
def fromBitsBE(tp: TypeForm[_coconut_typevar_A_25], bits: _coconut.typing.Sequence[Condition]) -> SBV[_coconut_typevar_A_25]:  #896 (line in Coconut source)
    """
    fromBitsBE :: SFiniteBits a => [SBool] -> SBV a
    -- a word from its bits, of which there have to be as many as the type has
    """  #900 (line in Coconut source)
    kind = kindOfType(tp)  #901 (line in Coconut source)
    bit = KBounded(False, 1)  #902 (line in Coconut source)
    if not (isinstance)(kind, KBounded) or kind.size != len(bits):  #903 (line in Coconut source)
        raise SBVTypeError(f"{len(bits)} bits don't make an {symbolicKind(kind)}")  #904 (line in Coconut source)
    word = reduce(  #905 (line in Coconut source)
        bvConcat,  #906 (line in Coconut source)
        [choose(condition(x), literalOf(bit, 1), literalOf(bit, 0)) for x in bits])  #907 (line in Coconut source)
    if word.kind != kind:  #909 (line in Coconut source)
        return _coconut_tail_call_of(make)("convert", None, (word,), kind)  #909 (line in Coconut source)
    return word  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBitsBE)  #896 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #912 (line in Coconut source)

@_coconut_tco  #915 (line in Coconut source)
def fromBitsLE(tp: TypeForm[_coconut_typevar_A_26], bits: _coconut.typing.Sequence[Condition]) -> SBV[_coconut_typevar_A_26]:  #912 (line in Coconut source)
    """
    fromBitsLE :: SFiniteBits a => [SBool] -> SBV a
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(fromBitsBE)(tp, bits[::-1])  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBitsLE)  #912 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #919 (line in Coconut source)

@_coconut_tco  #922 (line in Coconut source)
def setBitTo(x: SBV[_coconut_typevar_A_27], i: int, bit: Condition) -> SBV[_coconut_typevar_A_27]:  #919 (line in Coconut source)
    """
    setBitTo :: SBV a -> Int -> SBool -> SBV a
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of(choose)(condition(bit), x | (1 << i), x & ~(1 << i))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBitTo)  #919 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def msb(x: SBV[T.Any]) -> SBool:  #926 (line in Coconut source)
    """
    msb :: SBV a -> SBool
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(sTestBit)(x, _word(x).size - 1)  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(msb)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def lsb(x: SBV[T.Any]) -> SBool:  #933 (line in Coconut source)
    """
    lsb :: SBV a -> SBool
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(sTestBit)(x, 0)  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsb)  #933 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #940 (line in Coconut source)

def sPopCount(tp: TypeForm[_coconut_typevar_A_28], x: SBV[T.Any]) -> SBV[_coconut_typevar_A_28]:  #940 (line in Coconut source)
    """
    sPopCount :: SBV a -> SWord8
    -- how many bits are 1, as a number of any type, which comes first
    """  #944 (line in Coconut source)
    return (  #945 (line in Coconut source)
        (reduce)((_coconut.operator.add),  #949 (line in Coconut source)
        (map)(_coconut_partial(oneIf, tp),  #948 (line in Coconut source)
        (blastLE)(x))))  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sPopCount)  #940 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #953 (line in Coconut source)

@_coconut_tco  #956 (line in Coconut source)
def sCountLeadingZeros(tp: TypeForm[_coconut_typevar_A_29], x: SBV[T.Any]) -> SBV[_coconut_typevar_A_29]:  #953 (line in Coconut source)
    """
    sCountLeadingZeros :: SBV a -> SWord8
    """  #956 (line in Coconut source)
    return _coconut_tail_call_of(_zeros)(tp, blastBE(x))  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sCountLeadingZeros)  #953 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #960 (line in Coconut source)

@_coconut_tco  #963 (line in Coconut source)
def sCountTrailingZeros(tp: TypeForm[_coconut_typevar_A_30], x: SBV[T.Any]) -> SBV[_coconut_typevar_A_30]:  #960 (line in Coconut source)
    """
    sCountTrailingZeros :: SBV a -> SWord8
    """  #963 (line in Coconut source)
    return _coconut_tail_call_of(_zeros)(tp, blastLE(x))  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sCountTrailingZeros)  #960 (line in Coconut source)


def _zeros(tp: T.Any, bits: T.List[SBool]) -> SBV[T.Any]:  #967 (line in Coconut source)
    _coconut_where_kind_3 = kindOfType(tp)  #972 (line in Coconut source)


    return reduce(  #967 (line in Coconut source)
        lambda rest, item: choose(item[1], literalOf(_coconut_where_kind_3, item[0]), rest),  #968 (line in Coconut source)
        list(enumerate(bits))[::-1],  #969 (line in Coconut source)
        literalOf(_coconut_where_kind_3, len(bits)))  #970 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zeros)  #967 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #975 (line in Coconut source)

def fullAdder(x: SBV[_coconut_typevar_A_31], y: SBV[_coconut_typevar_A_31]) -> (_coconut.typing.Tuple[SBool, SBV[_coconut_typevar_A_31]]):  #975 (line in Coconut source)
    """
    fullAdder :: SFiniteBits a => SBV a -> SBV a -> (SBool, SBV a)
    -- a sum of words, and whether something was carried over
    """  #979 (line in Coconut source)
    _coconut_where_total_0 = x + y  #981 (line in Coconut source)


    return (_coconut_where_total_0 < x, _coconut_where_total_0)  #980 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullAdder)  #975 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #984 (line in Coconut source)

def fullMultiplier(x: SBV[_coconut_typevar_A_32], y: SBV[_coconut_typevar_A_32]) -> (_coconut.typing.Tuple[SBV[_coconut_typevar_A_32], SBV[_coconut_typevar_A_32]]):  #984 (line in Coconut source)
    """
    fullMultiplier :: SFiniteBits a => SBV a -> SBV a -> (SBV a, SBV a)
    -- the higher and lower half of a product
    """  #988 (line in Coconut source)
    _coconut_where_size_2 = _word(x).size  #990 (line in Coconut source)
    _coconut_where_product_0 = zeroExtend(2 * _coconut_where_size_2, x) * zeroExtend(2 * _coconut_where_size_2, y)  #991 (line in Coconut source)


    return (bvExtract(2 * _coconut_where_size_2 - 1, _coconut_where_size_2, _coconut_where_product_0), bvExtract(_coconut_where_size_2 - 1, 0, _coconut_where_product_0))  #989 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullMultiplier)  #984 (line in Coconut source)


def toBytes(x: SBV[T.Any]) -> T.List[SBV[T.Any]]:  #994 (line in Coconut source)
    """
    toBytes :: ByteConverter a => a -> [SWord 8]
    -- a word's bytes, from the highest
    """  #998 (line in Coconut source)
    return [  #999 (line in Coconut source)
        make("extract", (8 * i + 7, 8 * i), (x,), KBounded(False, 8))  #1000 (line in Coconut source)
        for i in range(_word(x).size // 8)  #1001 (line in Coconut source)
        ][::-1]  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBytes)  #994 (line in Coconut source)


def fromBytes(xs: _coconut.typing.Sequence[SBV[T.Any]]) -> SBV[T.Any]:  #1005 (line in Coconut source)
    """
    fromBytes :: ByteConverter a => [SWord 8] -> a
    """  #1008 (line in Coconut source)
    return reduce(bvConcat, xs)  #1009 (line in Coconut source)


# Counting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBytes)  #1005 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def pbLe(weighed: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Condition])], limit: int) -> SBool:  #1015 (line in Coconut source)
    """
    pbLe :: [(Int, SBool)] -> Int -> SBool
    -- whether the weights of the conditions that are true add up to at most so much
    """  #1019 (line in Coconut source)
    return _coconut_tail_call_of(_weighed)("<=", weighed, limit)  #1020 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbLe)  #1015 (line in Coconut source)


@_coconut_tco  #1023 (line in Coconut source)
def pbGe(weighed: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Condition])], limit: int) -> SBool:  #1023 (line in Coconut source)
    """
    pbGe :: [(Int, SBool)] -> Int -> SBool
    """  #1026 (line in Coconut source)
    return _coconut_tail_call_of(_weighed)(">=", weighed, limit)  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbGe)  #1023 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def pbEq(weighed: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Condition])], total: int) -> SBool:  #1030 (line in Coconut source)
    """
    pbEq :: [(Int, SBool)] -> Int -> SBool
    """  #1033 (line in Coconut source)
    return _coconut_tail_call_of(_weighed)("==", weighed, total)  #1034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbEq)  #1030 (line in Coconut source)


@_coconut_tco  #1037 (line in Coconut source)
def _weighed(op: str, weighed: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, Condition])], limit: int) -> SBool:  #1037 (line in Coconut source)
    _coconut_where_pairs_0 = list(weighed)  #1041 (line in Coconut source)


    return _coconut_tail_call_of(make)("weighed", (op, tuple((w for w, _ in _coconut_where_pairs_0)), limit), tuple(  #1038 (line in Coconut source)
        (condition(x) for _, x in _coconut_where_pairs_0))  #1039 (line in Coconut source)
        , KBool())  #1040 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weighed)  #1037 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def pbAtMost(xs: _coconut.typing.Iterable[Condition], n: int) -> SBool:  #1044 (line in Coconut source)
    """
    pbAtMost :: [SBool] -> Int -> SBool
    -- whether at most so many conditions are true
    """  #1048 (line in Coconut source)
    return _coconut_tail_call_of(pbLe)([(1, x) for x in xs], n)  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbAtMost)  #1044 (line in Coconut source)


@_coconut_tco  #1052 (line in Coconut source)
def pbAtLeast(xs: _coconut.typing.Iterable[Condition], n: int) -> SBool:  #1052 (line in Coconut source)
    """
    pbAtLeast :: [SBool] -> Int -> SBool
    """  #1055 (line in Coconut source)
    return _coconut_tail_call_of(pbGe)([(1, x) for x in xs], n)  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbAtLeast)  #1052 (line in Coconut source)


@_coconut_tco  #1059 (line in Coconut source)
def pbExactly(xs: _coconut.typing.Iterable[Condition], n: int) -> SBool:  #1059 (line in Coconut source)
    """
    pbExactly :: [SBool] -> Int -> SBool
    """  #1062 (line in Coconut source)
    return _coconut_tail_call_of(pbEq)([(1, x) for x in xs], n)  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbExactly)  #1059 (line in Coconut source)


@_coconut_tco  #1066 (line in Coconut source)
def pbMutexed(xs: _coconut.typing.Iterable[Condition]) -> SBool:  #1066 (line in Coconut source)
    """
    pbMutexed :: [SBool] -> SBool
    -- whether at most one condition is true
    """  #1070 (line in Coconut source)
    return _coconut_tail_call_of(pbAtMost)(xs, 1)  #1071 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbMutexed)  #1066 (line in Coconut source)


@_coconut_tco  #1074 (line in Coconut source)
def pbStronglyMutexed(xs: _coconut.typing.Iterable[Condition]) -> SBool:  #1074 (line in Coconut source)
    """
    pbStronglyMutexed :: [SBool] -> SBool
    -- whether exactly one condition is true
    """  #1078 (line in Coconut source)
    return _coconut_tail_call_of(pbExactly)(xs, 1)  #1079 (line in Coconut source)


# Arrays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pbStronglyMutexed)  #1074 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #1085 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #1085 (line in Coconut source)

@_coconut_tco  #1088 (line in Coconut source)
def readArray(array: SBV[ArrayOf[_coconut_typevar_K_0, _coconut_typevar_V_0]], key: _coconut.typing.Union[SBV[_coconut_typevar_K_0], _coconut_typevar_K_0]) -> SBV[_coconut_typevar_V_0]:  #1085 (line in Coconut source)
    """
    readArray :: (Eq key, SymVal key, SymVal val) => SArray key val -> SBV key -> SBV val
    """  #1088 (line in Coconut source)
    _coconut_where_kind_4 = T.cast(KArray, array.kind)  #1090 (line in Coconut source)


    return _coconut_tail_call_of(make)("select", None, (array, lifted(_coconut_where_kind_4.key, key)), _coconut_where_kind_4.value)  #1089 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readArray)  #1085 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #1093 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #1093 (line in Coconut source)

@_coconut_tco  #1100 (line in Coconut source)
def writeArray(  #1093 (line in Coconut source)
    array: SBV[ArrayOf[_coconut_typevar_K_1, _coconut_typevar_V_1]],  #1094 (line in Coconut source)
    key: _coconut.typing.Union[SBV[_coconut_typevar_K_1], _coconut_typevar_K_1],  #1095 (line in Coconut source)
    value: _coconut.typing.Union[SBV[_coconut_typevar_V_1], _coconut_typevar_V_1]  #1096 (line in Coconut source)
    ) -> SBV[ArrayOf[_coconut_typevar_K_1, _coconut_typevar_V_1]]:  #1097 (line in Coconut source)
    """
    writeArray :: SArray key val -> SBV key -> SBV val -> SArray key val
    """  #1100 (line in Coconut source)
    _coconut_where_kind_5 = T.cast(KArray, array.kind)  #1104 (line in Coconut source)


    return _coconut_tail_call_of(make)(  #1101 (line in Coconut source)
        "store", None, (array, lifted(_coconut_where_kind_5.key, key), lifted(_coconut_where_kind_5.value, value)), _coconut_where_kind_5)  #1102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeArray)  #1093 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #1107 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #1107 (line in Coconut source)

@_coconut_tco  #1111 (line in Coconut source)
def constArray(tp: TypeForm[_coconut_typevar_K_2], value: SBV[_coconut_typevar_V_2]) -> SBV[ArrayOf[_coconut_typevar_K_2, _coconut_typevar_V_2]]:  #1107 (line in Coconut source)
    """
    constArray :: (SymVal key, SymVal val) => SBV val -> SArray key val
    -- an array with the same value everywhere. The type of its keys comes first
    """  #1111 (line in Coconut source)
    return _coconut_tail_call_of(make)("array", None, (value,), KArray(kindOfType(tp), value.kind))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constArray)  #1107 (line in Coconut source)


_bound_names: T.Iterator[int] = _itertools.count(1)  #1115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1115 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #1118 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #1118 (line in Coconut source)

@_coconut_tco  #1122 (line in Coconut source)
def lambdaArray(tp: TypeForm[_coconut_typevar_K_3], func: _coconut.typing.Callable[[SBV[_coconut_typevar_K_3]], SBV[_coconut_typevar_V_3]]) -> SBV[ArrayOf[_coconut_typevar_K_3, _coconut_typevar_V_3]]:  #1118 (line in Coconut source)
    """
    lambdaArray :: (SymVal a, SymVal b) => (SBV a -> SBV b) -> SArray a b
    -- an array from what it holds for each key, whose type comes first
    """  #1122 (line in Coconut source)
    _coconut_where_key_0 = variable(kindOfType(tp), f"l!{next(_bound_names)}")  #1124 (line in Coconut source)
    _coconut_where_body_0 = func(_coconut_where_key_0)  #1125 (line in Coconut source)


    return _coconut_tail_call_of(make)("lambda", _coconut_where_key_0, (_coconut_where_body_0,), KArray(_coconut_where_key_0.kind, _coconut_where_body_0.kind))  #1123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lambdaArray)  #1118 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #1128 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #1128 (line in Coconut source)

@_coconut_tco  #1132 (line in Coconut source)
def listArray(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_K_4, _coconut_typevar_V_4])], default: _coconut_typevar_V_4) -> SBV[ArrayOf[_coconut_typevar_K_4, _coconut_typevar_V_4]]:  #1128 (line in Coconut source)
    """
    listArray :: [(a, b)] -> b -> SArray a b
    -- an array from some of its values, and all others'
    """  #1132 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(  #1133 (line in Coconut source)
        KArray(literal(pairs[0][0]).kind, literal(default).kind),  #1134 (line in Coconut source)
        ArrayModel(tuple(pairs), default))  #1135 (line in Coconut source)


# Functions that aren't known:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listArray)  #1128 (line in Coconut source)


def uninterpret(name: str, tp: T.Any) -> T.Any:  #1142 (line in Coconut source)
    """
    uninterpret :: SMTDefinable a => String -> a
    -- something that nothing is known about, other than its type: a value, or a function that
    --  gives the same for the same arguments

    f = uninterpret("f", type int -> int)
    f(literal(3)).kind  # KUnbounded()
    """  #1150 (line in Coconut source)
    _coconut_where_kind_6 = kindOfType(tp)  #1154 (line in Coconut source)


    return lambda *args: make("app", (name, _coconut_where_kind_6.args, _coconut_where_kind_6.result), tuple(  #1151 (line in Coconut source)
        map(lifted, _coconut_where_kind_6.args, args))  #1152 (line in Coconut source)
        , _coconut_where_kind_6.result) if (isinstance)(_coconut_where_kind_6, KFunction) else variable(_coconut_where_kind_6, name)  #1153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterpret)  #1142 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #1157 (line in Coconut source)

@_coconut_tco  #1161 (line in Coconut source)
def observe(name: str, x: SBV[_coconut_typevar_A_33]) -> SBV[_coconut_typevar_A_33]:  #1157 (line in Coconut source)
    """
    observe :: SymVal a => String -> SBV a -> SBV a
    -- the same value, which is also shown in solutions
    """  #1161 (line in Coconut source)
    if isSymbolic(x):  #1162 (line in Coconut source)
        return _coconut_tail_call_of(make)("label", name, (x,), x.kind)  #1162 (line in Coconut source)
    return _coconut_tail_call_of(_observed)(name, x)  #1162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(observe)  #1157 (line in Coconut source)


@_coconut_tco  #1165 (line in Coconut source)
def _observed(name: str, x: SBV[T.Any]) -> SBV[T.Any]:  #1165 (line in Coconut source)
    return _coconut_tail_call_of(make)("label", name, (x,), x.kind)  #1166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_observed)  #1165 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #1169 (line in Coconut source)

@_coconut_tco  #1174 (line in Coconut source)
def sAssert(name: str, test: Condition, x: SBV[_coconut_typevar_A_34], place: _coconut.typing.Optional[str]=None) -> SBV[_coconut_typevar_A_34]:  #1169 (line in Coconut source)
    """
    sAssert :: HasKind a => Maybe CallStack -> String -> SBool -> SBV a -> SBV a
    -- the same value, about which something has to be true whenever it's worked out, which safe
    --  checks
    """  #1174 (line in Coconut source)
    return _coconut_tail_call_of(make)("assert", (name, place), (condition(test), x), x.kind)  #1175 (line in Coconut source)


# Quantifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sAssert)  #1169 (line in Coconut source)


@_coconut_tco  #1181 (line in Coconut source)
def quantified(op: str, tps: _coconut.typing.Sequence[T.Any], func: _coconut.typing.Callable[..., Condition]) -> SBool:  #1181 (line in Coconut source)
    """What holds for all values of some types, or for any, by the quantifier's name."""  #1182 (line in Coconut source)
    _coconut_where_variables_0 = tuple(  #1184 (line in Coconut source)
        (variable(kindOfType(tp), f"b!{next(_bound_names)}") for tp in tps))  #1185 (line in Coconut source)


    return _coconut_tail_call_of(make)(op, _coconut_where_variables_0, (condition(func(*_coconut_where_variables_0)),), KBool())  #1183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantified)  #1181 (line in Coconut source)


def forAll(*tps: T.Any) -> _coconut.typing.Callable[[_coconut.typing.Callable[..., Condition]], SBool]:  #1189 (line in Coconut source)
    """
    quantifiedBool (\\(Forall x) -> ...)
    -- what's true of all values of some types:
    --  forAll(int, int)((x, y) => x + y == y + x)
    """  #1194 (line in Coconut source)
    return _coconut_partial(quantified, "forall", tps)  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #1189 (line in Coconut source)


def exists(*tps: T.Any) -> _coconut.typing.Callable[[_coconut.typing.Callable[..., Condition]], SBool]:  #1198 (line in Coconut source)
    """
    quantifiedBool (\\(Exists x) -> ...)
    -- what's true of some value: exists(int)(x => x > 3)
    """  #1202 (line in Coconut source)
    return _coconut_partial(quantified, "exists", tps)  #1203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #1198 (line in Coconut source)


def existsUnique(*tps: T.Any) -> _coconut.typing.Callable[[_coconut.typing.Callable[..., Condition]], SBool]:  #1206 (line in Coconut source)
    """
    quantifiedBool (\\(ExistsUnique x) -> ...)
    -- what's true of exactly one value
    """  #1210 (line in Coconut source)
    return lambda func: exists(*tps)(lambda *xs: condition(func(*xs)) & forAll(*tps)(  #1211 (line in Coconut source)
        lambda *ys: ~condition(func(*ys)) | sAnd(map(sameAs, xs, ys))))  #1212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(existsUnique)  #1206 (line in Coconut source)


__all__ = [  #1216 (line in Coconut source)
    "allEqual",  #1217 (line in Coconut source)
    "blastBE",  #1218 (line in Coconut source)
    "blastLE",  #1219 (line in Coconut source)
    "bvConcat",  #1220 (line in Coconut source)
    "bvDrop",  #1221 (line in Coconut source)
    "bvExtract",  #1222 (line in Coconut source)
    "bvTake",  #1223 (line in Coconut source)
    "Condition",  #1224 (line in Coconut source)
    "condition",  #1225 (line in Coconut source)
    "constArray",  #1226 (line in Coconut source)
    "distinct",  #1227 (line in Coconut source)
    "distinctExcept",  #1228 (line in Coconut source)
    "exists",  #1229 (line in Coconut source)
    "existsUnique",  #1230 (line in Coconut source)
    "forAll",  #1231 (line in Coconut source)
    "fromBitsBE",  #1232 (line in Coconut source)
    "fromBitsLE",  #1233 (line in Coconut source)
    "fromBool",  #1234 (line in Coconut source)
    "fromBytes",  #1235 (line in Coconut source)
    "fullAdder",  #1236 (line in Coconut source)
    "fullMultiplier",  #1237 (line in Coconut source)
    "inRange",  #1238 (line in Coconut source)
    "ite",  #1239 (line in Coconut source)
    "iteLazy",  #1240 (line in Coconut source)
    "lambdaArray",  #1241 (line in Coconut source)
    "listArray",  #1242 (line in Coconut source)
    "lsb",  #1243 (line in Coconut source)
    "msb",  #1244 (line in Coconut source)
    "observe",  #1245 (line in Coconut source)
    "oneIf",  #1246 (line in Coconut source)
    "pbAtLeast",  #1247 (line in Coconut source)
    "pbAtMost",  #1248 (line in Coconut source)
    "pbEq",  #1249 (line in Coconut source)
    "pbExactly",  #1250 (line in Coconut source)
    "pbGe",  #1251 (line in Coconut source)
    "pbLe",  #1252 (line in Coconut source)
    "pbMutexed",  #1253 (line in Coconut source)
    "pbStronglyMutexed",  #1254 (line in Coconut source)
    "quantified",  #1255 (line in Coconut source)
    "readArray",  #1256 (line in Coconut source)
    "rotateL",  #1257 (line in Coconut source)
    "rotateR",  #1258 (line in Coconut source)
    "sAll",  #1259 (line in Coconut source)
    "sAnd",  #1260 (line in Coconut source)
    "sAny",  #1261 (line in Coconut source)
    "sAssert",  #1262 (line in Coconut source)
    "sCase",  #1263 (line in Coconut source)
    "sCountLeadingZeros",  #1264 (line in Coconut source)
    "sCountTrailingZeros",  #1265 (line in Coconut source)
    "sDiv",  #1266 (line in Coconut source)
    "sDivides",  #1267 (line in Coconut source)
    "sDivMod",  #1268 (line in Coconut source)
    "sEDiv",  #1269 (line in Coconut source)
    "sEDivMod",  #1270 (line in Coconut source)
    "select",  #1271 (line in Coconut source)
    "sElem",  #1272 (line in Coconut source)
    "sEMod",  #1273 (line in Coconut source)
    "sEqual",  #1274 (line in Coconut source)
    "setBitTo",  #1275 (line in Coconut source)
    "sExtractBits",  #1276 (line in Coconut source)
    "sFalse",  #1277 (line in Coconut source)
    "sFromIntegral",  #1278 (line in Coconut source)
    "sGet",  #1279 (line in Coconut source)
    "signExtend",  #1280 (line in Coconut source)
    "sIs",  #1281 (line in Coconut source)
    "sMake",  #1282 (line in Coconut source)
    "smax",  #1283 (line in Coconut source)
    "smin",  #1284 (line in Coconut source)
    "sMod",  #1285 (line in Coconut source)
    "sNot",  #1286 (line in Coconut source)
    "sNotElem",  #1287 (line in Coconut source)
    "sOr",  #1288 (line in Coconut source)
    "sPopCount",  #1289 (line in Coconut source)
    "sPow",  #1290 (line in Coconut source)
    "sQuot",  #1291 (line in Coconut source)
    "sQuotRem",  #1292 (line in Coconut source)
    "sRealToSInteger",  #1293 (line in Coconut source)
    "sRealToSIntegerCeiling",  #1294 (line in Coconut source)
    "sRealToSIntegerTruncate",  #1295 (line in Coconut source)
    "sRem",  #1296 (line in Coconut source)
    "sRotateLeft",  #1297 (line in Coconut source)
    "sRotateRight",  #1298 (line in Coconut source)
    "sShiftLeft",  #1299 (line in Coconut source)
    "sShiftRight",  #1300 (line in Coconut source)
    "sSignedShiftArithRight",  #1301 (line in Coconut source)
    "sTestBit",  #1302 (line in Coconut source)
    "sTrue",  #1303 (line in Coconut source)
    "tuple_",  #1304 (line in Coconut source)
    "symbolicMerge",  #1305 (line in Coconut source)
    "toBytes",  #1306 (line in Coconut source)
    "uninterpret",  #1307 (line in Coconut source)
    "untuple",  #1308 (line in Coconut source)
    "writeArray",  #1309 (line in Coconut source)
    "zeroExtend", "_coconut_op_U2e_U26_U26", "_coconut_op_U2e_U7c_U7c", "_coconut_op_U2e_U3c_U2b_U3e", "_coconut_op_U2e_U7e_U26", "_coconut_op_U2e_U7e_U7c", "_coconut_op_U2e_U3d_U3e", "_coconut_op_U2e_U3c_U3d_U3e", "_coconut_op_U2e_U3d_U3d", "_coconut_op_U2e_U2f_U3d", "_coconut_op_U2e_U3d_U3d_U3d", "_coconut_op_U2e_U2f_U3d_U3d", "_coconut_op_U2e_U3c", "_coconut_op_U2e_U3c_U3d", "_coconut_op_U2e_U3e", "_coconut_op_U2e_U3e_U3d", "_coconut_op_U2e_U5e"]  #1310 (line in Coconut source)
