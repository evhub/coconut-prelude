#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8da2d46

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Tools/Overflow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Tools.Overflow: whether arithmetic on words goes past what they can hold, and arithmetic
that says so to `safe`.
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

from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import showBaseKind  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Model import blastLE  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import fromBool  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import msb  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sAnd  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sAssert  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sDiv  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sFromIntegral  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import signExtend  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sOr  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sTestBit  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import zeroExtend  #17 (line in Coconut source)
from prelude.typevars import TypeForm  #32 (line in Coconut source)



@_coconut_tco  #40 (line in Coconut source)
def _word(x: SBV[T.Any]) -> KBounded:  #40 (line in Coconut source)
    if (isinstance)(x.kind, KBounded):  #40 (line in Coconut source)
        return x.kind  #40 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #40 (line in Coconut source)
        f"Data.SBV.Tools.Overflow: expected a word, not {showBaseKind(x.kind)}")  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #40 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _wider(n: int, x: SBV[T.Any]) -> SBV[T.Any]:  #45 (line in Coconut source)
    """The same number in a word with more bits, which is signed if it's wanted to be."""  #46 (line in Coconut source)
    return _coconut_tail_call_of((signExtend if _word(x).signed else zeroExtend))(_word(x).size + n, x)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wider)  #45 (line in Coconut source)


def _outside(small: KBounded, x: SBV[T.Any]) -> SBool:  #50 (line in Coconut source)
    """Whether a number in a larger word doesn't fit into a smaller one."""  #51 (line in Coconut source)
    _coconut_where_low_0 = -(2**(small.size - 1)) if small.signed else 0  #53 (line in Coconut source)
    _coconut_where_high_0 = 2**(small.size - small.signed) - 1  #54 (line in Coconut source)


    return (x < _coconut_where_low_0) | (x > _coconut_where_high_0)  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outside)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _signed(n: int, x: SBV[T.Any]) -> SBV[T.Any]:  #57 (line in Coconut source)
    """A number as a larger word with a sign."""  #58 (line in Coconut source)
    return _coconut_tail_call_of(sFromIntegral)(  #59 (line in Coconut source)
        T.cast(T.Any, KBounded(True, _word(x).size + n)), x)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #57 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def bvAddO(x: SBV[_coconut_typevar_A_0], y: _coconut.typing.Union[SBV[_coconut_typevar_A_0], _coconut_typevar_A_0]) -> SBool:  #64 (line in Coconut source)
    """
    bvAddO :: ArithOverflow a => a -> a -> SBool
    -- whether a sum doesn't fit
    """  #68 (line in Coconut source)
    _coconut_where_other_0 = _like(x, y)  #70 (line in Coconut source)


    return _coconut_tail_call_of(_outside)(_word(x), _wider(1, x) + _wider(1, _coconut_where_other_0))  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvAddO)  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def bvSubO(x: SBV[_coconut_typevar_A_1], y: _coconut.typing.Union[SBV[_coconut_typevar_A_1], _coconut_typevar_A_1]) -> SBool:  #73 (line in Coconut source)
    """
    bvSubO :: ArithOverflow a => a -> a -> SBool
    """  #76 (line in Coconut source)
    if _word(x).signed:  #77 (line in Coconut source)
        return _coconut_tail_call_of(_wide_difference)(x, _like(x, y))  #77 (line in Coconut source)
    return x < _like(x, y)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvSubO)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _wide_difference(x: SBV[T.Any], y: SBV[T.Any]) -> SBool:  #80 (line in Coconut source)
    return _coconut_tail_call_of(_outside)(_word(x), _wider(1, x) - _wider(1, y))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wide_difference)  #80 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def bvMulO(x: SBV[_coconut_typevar_A_2], y: _coconut.typing.Union[SBV[_coconut_typevar_A_2], _coconut_typevar_A_2]) -> SBool:  #84 (line in Coconut source)
    """
    bvMulO :: ArithOverflow a => a -> a -> SBool
    """  #87 (line in Coconut source)
    _coconut_where_size_0 = _word(x).size  #89 (line in Coconut source)


    return _coconut_tail_call_of(_outside)(_word(x), _wider(_coconut_where_size_0, x) * _wider(_coconut_where_size_0, _like(x, y)))  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvMulO)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def bvDivO(x: SBV[_coconut_typevar_A_3], y: _coconut.typing.Union[SBV[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> SBool:  #92 (line in Coconut source)
    """
    bvDivO :: ArithOverflow a => a -> a -> SBool
    -- only the smallest number divided by -1 doesn't fit
    """  #96 (line in Coconut source)
    if _word(x).signed:  #97 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([bvNegO(x), _like(x, y) == -1])  #97 (line in Coconut source)
    return _coconut_tail_call_of(fromBool)(False)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvDivO)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def bvNegO(x: SBV[_coconut_typevar_A_4]) -> SBool:  #100 (line in Coconut source)
    """
    bvNegO :: ArithOverflow a => a -> SBool
    """  #103 (line in Coconut source)
    if _word(x).signed:  #104 (line in Coconut source)
        return x == -(2**(_word(x).size - 1))  #104 (line in Coconut source)
    return _coconut_tail_call_of(fromBool)(False)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bvNegO)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _like(x: SBV[T.Any], y: T.Any) -> SBV[T.Any]:  #107 (line in Coconut source)
    if (isinstance)(y, SBV):  #108 (line in Coconut source)
        return y  #108 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(x.kind, y)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _checked(op: str, wrong: SBool, x: SBV[T.Any], result: SBV[T.Any]) -> SBV[T.Any]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(sAssert)(f"{showBaseKind(x.kind)} {op} overflows", sNot(wrong), result)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #111 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _coconut_op_U2b_U21(x: SBV[T.Any], y: T.Any):  #115 (line in Coconut source)
    """
    (+!) :: CheckedArithmetic a => SBV a -> SBV a -> SBV a
    -- a sum, which has to fit
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_checked)("addition", bvAddO(x, y), x, x + y)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U21)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _coconut_op_U2d_U21(x: SBV[T.Any], y: T.Any):  #123 (line in Coconut source)
    """
    (-!) :: CheckedArithmetic a => SBV a -> SBV a -> SBV a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(_checked)("subtraction", bvSubO(x, y), x, x - y)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U21)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _coconut_op_U2a_U21(x: SBV[T.Any], y: T.Any):  #130 (line in Coconut source)
    """
    (*!) :: CheckedArithmetic a => SBV a -> SBV a -> SBV a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(_checked)("multiplication", bvMulO(x, y), x, x * y)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U21)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _coconut_op_U2f_U21(x: SBV[T.Any], y: T.Any):  #137 (line in Coconut source)
    """
    (/!) :: CheckedArithmetic a => SBV a -> SBV a -> SBV a
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_checked)("division", bvDivO(x, y), x, sDiv(x, y))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U21)  #137 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def negateChecked(x: SBV[_coconut_typevar_A_5]) -> SBV[_coconut_typevar_A_5]:  #144 (line in Coconut source)
    """
    negateChecked :: CheckedArithmetic a => SBV a -> SBV a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_checked)("unary negation", bvNegO(x), x, -x)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negateChecked)  #144 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #151 (line in Coconut source)

def sFromIntegralO(tp: TypeForm[_coconut_typevar_B_0], x: SBV[T.Any]) -> (_coconut.typing.Tuple[SBV[_coconut_typevar_B_0], (_coconut.typing.Tuple[SBool, SBool])]):  #151 (line in Coconut source)
    """
    sFromIntegralO :: (Integral a, HasKind b, Num b, SymVal b) => SBV a -> (SBV b, (SBool, SBool))
    -- a number in another type, and whether it's too small or too large for that
    """  #155 (line in Coconut source)
    return (sFromIntegral(tp, x), _too_far(tp if (isinstance)(tp, Kind) else kindOfType(tp), x))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFromIntegralO)  #151 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _too_far(kind: Kind, x: SBV[T.Any]) -> (_coconut.typing.Tuple[SBool, SBool]):  #159 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(KUnbounded, _coconut.typing.cast(KUnbounded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #161 (line in Coconut source)
            return (fromBool(False), fromBool(False))  #161 (line in Coconut source)
        if _coconut.isinstance(kind, KBounded):  #162 (line in Coconut source)
            signed = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[0]  #162 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #162 (line in Coconut source)
            _coconut_where_low_1 = -(2**(size - 1)) if signed else 0  #163 (line in Coconut source)
            _coconut_where_high_1 = 2**(size - signed) - 1  #164 (line in Coconut source)
            _coconut_where_number_0 = x if (isinstance)(x.kind, KUnbounded) else (  #165 (line in Coconut source)
                _signed(1, x)  #166 (line in Coconut source)
                if _word(x).size > size  #167 (line in Coconut source)
                else _signed(size - _word(x).size + 2, x))  #168 (line in Coconut source)
            return (_coconut_where_number_0 < _coconut_where_low_1, _coconut_where_number_0 > _coconut_where_high_1)  #162 (line in Coconut source)

        return error(  #170 (line in Coconut source)
            f"sFromIntegralO: expected whole numbers, not {showBaseKind(kind)}")  #171 (line in Coconut source)


else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('0 kind, x', {"kind": 'Kind', "x": 'SBV[T.Any]', "return": '(_coconut.typing.Tuple[SBool, SBool])'})  #159 (line in Coconut source)
    def _too_far(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, KUnbounded if TYPE_CHECKING or _coconut_type(KUnbounded) is _coconut_type else _coconut_checkable(KUnbounded)):  #161 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #161 (line in Coconut source)
                        _coconut_match_check_0 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, KUnbounded, 'KUnbounded', 0, ())  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)

                return (fromBool(False), fromBool(False))  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #162 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #162 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_signed = _coconut_match_temp_4[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_4[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #162 (line in Coconut source)
                        _coconut_match_check_0 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, KBounded, 'KBounded', 2, ())  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                signed = _coconut_match_set_name_signed  #162 (line in Coconut source)
                size = _coconut_match_set_name_size  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                _coconut_where_low_1 = -(2**(size - 1)) if signed else 0  #163 (line in Coconut source)
                _coconut_where_high_1 = 2**(size - signed) - 1  #164 (line in Coconut source)
                _coconut_where_number_0 = x if (isinstance)(x.kind, KUnbounded) else (  #165 (line in Coconut source)
                    _signed(1, x)  #166 (line in Coconut source)
                    if _word(x).size > size  #167 (line in Coconut source)
                    else _signed(size - _word(x).size + 2, x))  #168 (line in Coconut source)
                return (_coconut_where_number_0 < _coconut_where_low_1, _coconut_where_number_0 > _coconut_where_high_1)  #162 (line in Coconut source)


        if not _coconut_match_check_0:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #170 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #170 (line in Coconut source)
                    f"sFromIntegralO: expected whole numbers, not {showBaseKind(kind)}")  #171 (line in Coconut source)



        if not _coconut_match_check_0:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _too_far', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #159 (line in Coconut source)




_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def sFromIntegralChecked(tp: TypeForm[_coconut_typevar_B_1], x: SBV[T.Any]) -> SBV[_coconut_typevar_B_1]:  #175 (line in Coconut source)
    """
    sFromIntegralChecked :: (Integral a, HasKind b, Num b, SymVal b) => SBV a -> SBV b
    """  #178 (line in Coconut source)
    _coconut_where_result_0, (_coconut_where_small_0, _coconut_where_large_0) = sFromIntegralO(tp, x)  #184 (line in Coconut source)
    _coconut_where_text_0 = f"Casting from {showBaseKind(x.kind)} to {showBaseKind(_coconut_where_result_0.kind)}"  #185 (line in Coconut source)


    return _coconut_tail_call_of(sAssert)(  #179 (line in Coconut source)
        f"{_coconut_where_text_0} underflows",  #180 (line in Coconut source)
        sNot(_coconut_where_small_0),  #181 (line in Coconut source)
        sAssert(f"{_coconut_where_text_0} overflows", sNot(_coconut_where_large_0), _coconut_where_result_0))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sFromIntegralChecked)  #175 (line in Coconut source)


def _last_place(x: SBV[T.Any]) -> SBV[T.Any]:  #188 (line in Coconut source)
    """The highest place at which a number has a bit that's not the same as its sign."""  #189 (line in Coconut source)
    _coconut_where_places_0 = KBounded(False, _word(x).size.bit_length() + 1)  #195 (line in Coconut source)


    return reduce(  #190 (line in Coconut source)
        lambda found, item: ite(item[1] ^ msb(x), literalOf(_coconut_where_places_0, item[0]), found),  #191 (line in Coconut source)
        enumerate(blastLE(x)[:-1]),  #192 (line in Coconut source)
        literalOf(_coconut_where_places_0, 0))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_place)  #188 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #198 (line in Coconut source)

def signedMulOverflow(x: SBV[_coconut_typevar_A_6], y: SBV[_coconut_typevar_A_6]) -> SBool:  #198 (line in Coconut source)
    """
    signedMulOverflow :: SInt n -> SInt n -> SBool
    -- the same as bvMulO for numbers with signs, by a faster way (Hacker's Delight's), which goes
    --  by how many bits of each number aren't just copies of its sign
    """  #203 (line in Coconut source)
    _coconut_where_size_1 = _word(x).size  #208 (line in Coconut source)
    _coconut_where_product_0 = _wider(1, x) * _wider(1, y)  #209 (line in Coconut source)


    return (x != 0) & (y != 0) & sOr([  #204 (line in Coconut source)
        _last_place(x) + _last_place(y) > _coconut_where_size_1 - 2,  #205 (line in Coconut source)
        sTestBit(_coconut_where_product_0, _coconut_where_size_1) ^ sTestBit(_coconut_where_product_0, _coconut_where_size_1 - 1)])  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedMulOverflow)  #198 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "bvAddO",  #213 (line in Coconut source)
    "bvDivO",  #214 (line in Coconut source)
    "bvMulO",  #215 (line in Coconut source)
    "bvNegO",  #216 (line in Coconut source)
    "bvSubO",  #217 (line in Coconut source)
    "negateChecked",  #218 (line in Coconut source)
    "sFromIntegralChecked",  #219 (line in Coconut source)
    "sFromIntegralO",  #220 (line in Coconut source)
    "signedMulOverflow", "_coconut_op_U2b_U21", "_coconut_op_U2d_U21", "_coconut_op_U2a_U21", "_coconut_op_U2f_U21"]  #221 (line in Coconut source)
