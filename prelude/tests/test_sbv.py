#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe00ea450

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_sbv.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Data.SBV, most of which are the sbv package's own examples with the results that its
documentation gives.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import shutil  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction  #8 (line in Coconut source)
from itertools import cycle as _cycle  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.Int import Int16  #18 (line in Coconut source)
from prelude.Data.Int import Int32  #18 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #19 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.SBV")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Data.SBV import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Data.SBV import _coconut_op_U2e_U3c_U3d_U3e  #21 (line in Coconut source)
from prelude.Data.SBV import _coconut_op_U2e_U3d_U3e  #21 (line in Coconut source)
from prelude.Data.SBV import _coconut_op_U2e_U3d_U3d  #21 (line in Coconut source)
from prelude.Data.SBV.Control import caseSplit  #22 (line in Coconut source)
from prelude.Data.SBV.Control import checkSat  #22 (line in Coconut source)
from prelude.Data.SBV.Control import checkSatAssuming  #22 (line in Coconut source)
from prelude.Data.SBV.Control import getAssertionStackDepth  #22 (line in Coconut source)
from prelude.Data.SBV.Control import getUnsatCore  #22 (line in Coconut source)
from prelude.Data.SBV.Control import getValue  #22 (line in Coconut source)
from prelude.Data.SBV.Control import inNewAssertionStack  #22 (line in Coconut source)
from prelude.Data.SBV.Control import pop  #22 (line in Coconut source)
from prelude.Data.SBV.Control import push  #22 (line in Coconut source)
from prelude.Data.SBV.Control import query  #22 (line in Coconut source)
from prelude.Data.SBV.Control import Sat  #22 (line in Coconut source)
from prelude.Data.SBV.Control import Unsat  #22 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Query  #27 (line in Coconut source)
from prelude.Data.SBV.Tools.BMC import bmcCover  #28 (line in Coconut source)
from prelude.Data.SBV.Tools.BMC import bmcRefute  #28 (line in Coconut source)
from prelude.Data.SBV.Tools.Induction import induct  #29 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import bvAddO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import bvDivO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import bvMulO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import bvNegO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import bvSubO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import sFromIntegralChecked  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import sFromIntegralO  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import signedMulOverflow  #30 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import _coconut_op_U2b_U21  #34 (line in Coconut source)
from prelude.Data.SBV.Tools.Overflow import _coconut_op_U2a_U21  #34 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import crc  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import pAdd  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import pDivMod  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import pMult  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import polynomial  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import showPoly  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Polynomial import showPolynomial  #35 (line in Coconut source)
from prelude.Data.SBV.Tools.Range import ranges  #38 (line in Coconut source)
from prelude.Data.SBV.Tools.STree import mkSTree  #39 (line in Coconut source)
from prelude.Data.SBV.Tools.STree import readSTree  #39 (line in Coconut source)
from prelude.Data.SBV.Tools.STree import writeSTree  #39 (line in Coconut source)
from prelude.Data.Word import Word16  #40 (line in Coconut source)
from prelude.Data.Word import Word32  #40 (line in Coconut source)
from prelude.Data.Word import Word8  #40 (line in Coconut source)
from prelude.tests.helpers import raised  #41 (line in Coconut source)

QED = "Q.E.D."  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def shown(m: T.Any) -> str:  #46 (line in Coconut source)
    return _coconut_tail_call_of(show)(unIO(m))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def proved(goal: T.Any) -> str:  #49 (line in Coconut source)
    return _coconut_tail_call_of(shown)(prove(goal))  #49 (line in Coconut source)


# Proofs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proved)  #49 (line in Coconut source)


def test_prove():  #55 (line in Coconut source)
    def _coconut_lambda_0(x: SWord8, y: SWord8):  #56 (line in Coconut source)
        return (x ^ y) + 2 * (x & y) == x + y  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"SWord8": lambda: SWord8})  #56 (line in Coconut source)



    assert proved(_coconut_lambda_0) == QED  #56 (line in Coconut source)
    def _coconut_lambda_1(x: SWord8):  #57 (line in Coconut source)
        return x + 1 > x  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"SWord8": lambda: SWord8})  #57 (line in Coconut source)



    assert proved(_coconut_lambda_1) == (  #57 (line in Coconut source)
        "Falsifiable. Counter-example:\n  s0 = 255 :: Word8")  #58 (line in Coconut source)
    assert proved(True) == QED  #60 (line in Coconut source)
    assert proved(False) == "Falsifiable"  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _coconut_lambda_2(p: SBool, q: SBool):  #62 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))(((_coconut_op_U2e_U3d_U3e)(((_coconut_op_U2e_U3d_U3e)(p, q)), p)), p)  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"SBool": lambda: SBool})  #62 (line in Coconut source)



    assert proved(_coconut_lambda_2) == QED  #62 (line in Coconut source)
    def _coconut_lambda_3(x: SInteger):  #63 (line in Coconut source)
        return x * x >= 0  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"SInteger": lambda: SInteger})  #63 (line in Coconut source)



    assert unIO(isTheorem(_coconut_lambda_3))  #63 (line in Coconut source)
    def _coconut_lambda_4(x: SInteger):  #64 (line in Coconut source)
        return x * x > 0  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"SInteger": lambda: SInteger})  #64 (line in Coconut source)



    assert not unIO(isTheorem(_coconut_lambda_4))  #64 (line in Coconut source)



def test_numbers():  #67 (line in Coconut source)
    # squares of sums, which needs to know how products behave
    def _coconut_lambda_5(x: SInteger, y: SInteger):  #71 (line in Coconut source)
        return (x + y)**2 == x * x + 2 * x * y + y * y  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #69 (line in Coconut source)
            lambda: {"SInteger": lambda: SInteger})  #71 (line in Coconut source)



    assert (  #69 (line in Coconut source)
        proved(_coconut_lambda_5)  #70 (line in Coconut source)
        == QED)  #73 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _coconut_lambda_6(x: SReal, y: SReal):  #75 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))((x < y), (x < (x + y) / 2))  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"SReal": lambda: SReal})  #75 (line in Coconut source)



    assert proved(_coconut_lambda_6) == QED  #75 (line in Coconut source)
    def _coconut_lambda_7(x: SInteger, y: SInteger):  #76 (line in Coconut source)
        return (x * y == 77) & (x > 1) & (y > x)  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"SInteger": lambda: SInteger})  #76 (line in Coconut source)

    # there are infinitely many solutions in real numbers, but none in whole ones

    assert shown(sat(_coconut_lambda_7)) == (  #76 (line in Coconut source)
        "Satisfiable. Model:\n  s0 =  7 :: Integer\n  s1 = 11 :: Integer")  #77 (line in Coconut source)

    def _coconut_lambda_8(x: SReal):  #80 (line in Coconut source)
        return 2 * x == 1  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"SReal": lambda: SReal})  #80 (line in Coconut source)



    assert unIO(isSatisfiable(_coconut_lambda_8))  #80 (line in Coconut source)
    def _coconut_lambda_9(x: SInteger):  #81 (line in Coconut source)
        return 2 * x == 1  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"SInteger": lambda: SInteger})  #81 (line in Coconut source)



    assert not unIO(isSatisfiable(_coconut_lambda_9))  #81 (line in Coconut source)



def test_bit_tricks():  #84 (line in Coconut source)
    """Documentation.SBV.Examples.BitPrecise.BitTricks"""  #85 (line in Coconut source)
    def _coconut_lambda_10(x: SInt32, y: SInt32):  #86 (line in Coconut source)
        return (y ^ ((x ^ y) & ite(x < y, literal(Int32(-1)), literal(Int32(0)))) == smin(x, y))  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"SInt32": lambda: SInt32})  #86 (line in Coconut source)



    assert proved(  #86 (line in Coconut source)
        _coconut_lambda_10) == QED  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _coconut_lambda_11(x: SInt32, y: SInt32):  #89 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))((x ^ y < 0), (((x >= 0) & (y < 0)) | ((x < 0) & (y >= 0))))  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"SInt32": lambda: SInt32})  #89 (line in Coconut source)



    assert proved(  #89 (line in Coconut source)
        _coconut_lambda_11) == QED  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _coconut_lambda_12(x: SWord32):  #92 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(((x != 0) & ((x & (x - 1)) == 0)), sAny(lambda i: x == 2**i, range(32)))  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None, lambda: {"SWord32": lambda: SWord32})  #92 (line in Coconut source)



    assert proved(  #92 (line in Coconut source)
        _coconut_lambda_12) == QED  #94 (line in Coconut source)



def _few_bits(x: T.Any) -> T.Any:  #97 (line in Coconut source)
    pairs = x - ((x >> 1) & 0x5555)  #98 (line in Coconut source)
    fours = (pairs & 0x3333) + ((pairs >> 2) & 0x3333)  #99 (line in Coconut source)
    return (((fours + (fours >> 4)) & 0x0F0F) * 0x0101) >> 8  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_few_bits)  #97 (line in Coconut source)


def test_population_count():  #103 (line in Coconut source)
    def _coconut_lambda_13(x: SWord16):  #104 (line in Coconut source)
        return _few_bits(x) == sPopCount(Word16, x)  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13, None, lambda: {"SWord16": lambda: SWord16})  #104 (line in Coconut source)



    assert proved(_coconut_lambda_13) == QED  #104 (line in Coconut source)



def test_uninterpreted_functions():  #107 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Word8, Word8], Word16]  #108 (line in Coconut source)
    f = uninterpret("f", _coconut.Annotated['_coconut.typing.Callable[[Word8, Word8], Word16]', _coconut_type_expr_0])  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _coconut_lambda_14(x: SWord8, y: SWord8, z: SWord8):  #109 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))((x == y + 2), (f(x, z) == f(y + 2, z)))  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14, None, lambda: {"SWord8": lambda: SWord8})  #109 (line in Coconut source)



    assert proved(  #109 (line in Coconut source)
        _coconut_lambda_14) == QED  #111 (line in Coconut source)
    def _coconut_lambda_15(x: SWord8, y: SWord8, z: SWord8):  #112 (line in Coconut source)
        return f(x, z) == f(y, z)  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"SWord8": lambda: SWord8})  #112 (line in Coconut source)



    assert proved(_coconut_lambda_15).startswith(  #112 (line in Coconut source)
        "Falsifiable. Counter-example:\n  s0 =")  #113 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #115 (line in Coconut source)
    g = uninterpret("g", _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_1])  #115 (line in Coconut source)
    def _coconut_lambda_16(x: SInteger):  #116 (line in Coconut source)
        return (x == 0) & (g(x) == 3) & (g(x + 1) == -4)  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"SInteger": lambda: SInteger})  #116 (line in Coconut source)



    assert shown(sat(_coconut_lambda_16)) == (  #116 (line in Coconut source)
        "Satisfiable. Model:\n  s0 = 0 :: Integer\n\n  g :: Integer -> Integer\n"  #117 (line in Coconut source)
        + "  g 1 = -4\n  g _ =  3")  #118 (line in Coconut source)



def test_functions_and_arrays():  #122 (line in Coconut source)
    """Documentation.SBV.Examples.Uninterpreted.AUF"""  #123 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Word32], Word32]  #124 (line in Coconut source)
    f = uninterpret("f", _coconut.Annotated['_coconut.typing.Callable[[Word32], Word32]', _coconut_type_expr_2])  #124 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _coconut_lambda_17(x: SWord32, y: SWord32, a: SArray[Word32, Word32]):  #125 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))((x + 2 == y),  #126 (line in Coconut source)
            (f(readArray(writeArray(a, x, 3), y - 2)) == f(y - x + 1)))  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_17, None, lambda: {"SWord32": lambda: SWord32, "SArray": lambda: SArray, "Word32": lambda: Word32})  #125 (line in Coconut source)



    assert proved(  #125 (line in Coconut source)
        _coconut_lambda_17) == QED  #128 (line in Coconut source)



def test_shannon():  #131 (line in Coconut source)
    """Documentation.SBV.Examples.Uninterpreted.Shannon"""  #132 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool, bool], bool]  #133 (line in Coconut source)
    f = uninterpret("f", _coconut.Annotated['_coconut.typing.Callable[[bool, bool, bool], bool]', _coconut_type_expr_3])  #133 (line in Coconut source)
    yes = lambda y, z: f(sTrue, y, z)  #134 (line in Coconut source)
    no = lambda y, z: f(sFalse, y, z)  #135 (line in Coconut source)
    def _coconut_lambda_18(x: SBool, y: SBool, z: SBool):  #136 (line in Coconut source)
        return (f(x, y, z) == ((x & yes(y, z)) | (~x & no(y, z))))  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_18, None, lambda: {"SBool": lambda: SBool})  #136 (line in Coconut source)



    assert proved(  #136 (line in Coconut source)
        _coconut_lambda_18) == QED  #138 (line in Coconut source)
    def _coconut_lambda_19(x: SBool, y: SBool, z: SBool):  #139 (line in Coconut source)
        return (f(x, y, z) == ((x | no(y, z)) & (~x | yes(y, z))))  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_19, None, lambda: {"SBool": lambda: SBool})  #139 (line in Coconut source)



    assert proved(  #139 (line in Coconut source)
        _coconut_lambda_19) == QED  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _coconut_lambda_20(y: SBool, z: SBool):  #142 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(~(yes(y, z) ^ no(y, z)), (yes(y, z) == no(y, z)))  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_20, None, lambda: {"SBool": lambda: SBool})  #142 (line in Coconut source)



    assert proved(  #142 (line in Coconut source)
        _coconut_lambda_20) == QED  #144 (line in Coconut source)



def test_quantifiers():  #147 (line in Coconut source)
    assert proved(exists(int)(lambda x: forAll(int)(lambda y: x * y == y))) == QED  #148 (line in Coconut source)
    assert proved(forAll(int)(lambda x: exists(int)(lambda y: x < y))) == QED  #149 (line in Coconut source)
    assert proved(exists(int)(lambda y: forAll(int)(lambda x: x < y))).startswith("Falsifiable")  #150 (line in Coconut source)
    assert proved(existsUnique(int)(lambda x: x + 3 == 5)) == QED  #151 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], bool]  #152 (line in Coconut source)
    drinks = uninterpret("drinks", _coconut.Annotated['_coconut.typing.Callable[[int], bool]', _coconut_type_expr_4])  #152 (line in Coconut source)
    assert proved(exists(int)(lambda x: (_coconut_op_U2e_U3d_U3e)(drinks(x), forAll(int)(lambda y: drinks(y))))) == QED  #153 (line in Coconut source)


# Solutions:



def _enclosed(title: str, lines: T.List[str]) -> str:  #159 (line in Coconut source)
    return "\n".join(  #159 (line in Coconut source)
        [title, *(f"  {x}" for x in lines)])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #159 (line in Coconut source)


@do  #164 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
async def _send_more_money() -> Symbolic[SBool]:  #165 (line in Coconut source)
    letters = await sIntegers("sendmory")  #166 (line in Coconut source)
    s, e, n, d, m, o, r, y = letters  #167 (line in Coconut source)
    number = lambda xs: reduce(lambda total, x: total * 10 + x, xs)  #168 (line in Coconut source)
    await constrain(sAll(lambda x: (x >= 0) & (x <= 9), letters))  #169 (line in Coconut source)
    await constrain(distinct(letters))  #170 (line in Coconut source)
    await constrain((s != 0) & (m != 0))  #171 (line in Coconut source)
    return solve(  #172 (line in Coconut source)
        [number([s, e, n, d]) + number([m, o, r, e]) == number([m, o, n, e, y]),])  #173 (line in Coconut source)



def test_send_more_money():  #177 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.SendMoreMoney"""  #178 (line in Coconut source)
    assert shown(allSat(_send_more_money())) == _enclosed("Solution #1:", [  #179 (line in Coconut source)
        f"{name} = {x} :: Integer"  #180 (line in Coconut source)
        for name, x in zip("sendmory", [9, 5, 6, 7, 1, 0, 8, 2])  #181 (line in Coconut source)
        ]) + "\nThis is the only solution."  #182 (line in Coconut source)



class _coconut_union_Month(_coconut.union_base):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    if TYPE_CHECKING:  #185 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[May], _coconut.typing.Type[Jun], _coconut.typing.Type[Jul], _coconut.typing.Type[Aug]], ...]]'  #185 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Month]]'  #185 (line in Coconut source)
    else:  #185 (line in Coconut source)
        _coconut_union_variants = ('May', 'Jun', 'Jul', 'Aug')  #185 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Month = _coconut.class_named(_coconut_py_str('Month'))(_coconut_union_Month)  #185 (line in Coconut source)
class May(_coconut_union_Month, _coconut.collections.namedtuple("May", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

class Jun(_coconut_union_Month, _coconut.collections.namedtuple("Jun", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

class Jul(_coconut_union_Month, _coconut.collections.namedtuple("Jul", ()), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)

class Aug(_coconut_union_Month, _coconut.collections.namedtuple("Aug", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)



if TYPE_CHECKING:  #185 (line in Coconut source)
    Month: _coconut.typing.TypeAlias = May | Jun | Jul | Aug  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    _coconut_union_Month.__union_variants__ = (May, Jun, Jul, Aug)  #185 (line in Coconut source)
    _coconut_union_Month.__union__ = _coconut_union_Month  #185 (line in Coconut source)
    Month = _coconut_union_Month  #185 (line in Coconut source)

class _coconut_union_Day(_coconut.union_base):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[D14], _coconut.typing.Type[D15], _coconut.typing.Type[D16], _coconut.typing.Type[D17], _coconut.typing.Type[D18], _coconut.typing.Type[D19]], ...]]'  #192 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Day]]'  #192 (line in Coconut source)
    else:  #192 (line in Coconut source)
        _coconut_union_variants = ('D14', 'D15', 'D16', 'D17', 'D18', 'D19')  #192 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Day = _coconut.class_named(_coconut_py_str('Day'))(_coconut_union_Day)  #192 (line in Coconut source)
class D14(_coconut_union_Day, _coconut.collections.namedtuple("D14", ()), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ()  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

class D15(_coconut_union_Day, _coconut.collections.namedtuple("D15", ()), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ()  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

class D16(_coconut_union_Day, _coconut.collections.namedtuple("D16", ()), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class D17(_coconut_union_Day, _coconut.collections.namedtuple("D17", ()), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)

class D18(_coconut_union_Day, _coconut.collections.namedtuple("D18", ()), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ()  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

class D19(_coconut_union_Day, _coconut.collections.namedtuple("D19", ()), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)



if TYPE_CHECKING:  #192 (line in Coconut source)
    Day: _coconut.typing.TypeAlias = D14 | D15 | D16 | D17 | D18 | D19  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    _coconut_union_Day.__union_variants__ = (D14, D15, D16, D17, D18, D19)  #192 (line in Coconut source)
    _coconut_union_Day.__union__ = _coconut_union_Day  #192 (line in Coconut source)
    Day = _coconut_union_Day  #192 (line in Coconut source)

_DATES: T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])] = [  #201 (line in Coconut source)
    (May, [D15(), D16(), D19()]),  #202 (line in Coconut source)
    (Jun, [D17(), D18()]),  #203 (line in Coconut source)
    (Jul, [D14(), D16()]),  #204 (line in Coconut source)
    (Aug, [D14(), D15(), D17()])]  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _possible(month: T.Any, day: T.Any) -> SBool:  #209 (line in Coconut source)
    return _coconut_tail_call_of(sAnd)(((_coconut_op_U2e_U3d_U3e)(((_coconut_op_U2e_U3d_U3d)(month, m())), sElem(day, days)) for m, days in _DATES))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible)  #209 (line in Coconut source)


@do  #213 (line in Coconut source)
@_coconut_lazy_annotated  #214 (line in Coconut source)
async def _birthday() -> Symbolic[Unit]:  #214 (line in Coconut source)
    month = await free(Month, "birthMonth")  #215 (line in Coconut source)
    day = await free(Day, "birthDay")  #216 (line in Coconut source)
    await constrain(_possible(month, day))  #217 (line in Coconut source)
    unsure_of_day = lambda m: exists(Day, Day)(  #218 (line in Coconut source)
        lambda d, e: _possible(m, d) & _possible(m, e) & (d != e))  #219 (line in Coconut source)
    unsure_of_month = lambda d: exists(Month, Month)(  #221 (line in Coconut source)
        lambda m, n: _possible(m, d) & _possible(n, d) & (m != n))  #222 (line in Coconut source)
    others_unsure = lambda m: forAll(Day)(lambda d: (_coconut_op_U2e_U3d_U3e)(_possible(m, d), unsure_of_month(d)))  #224 (line in Coconut source)
    first = lambda m, d: _possible(m, d) & unsure_of_day(m) & others_unsure(m)  #225 (line in Coconut source)
    month_known = lambda d: forAll(Month, Month)(  #226 (line in Coconut source)
        lambda m, n: (_coconut_op_U2e_U3d_U3e)((first(m, d) & first(n, d)), (m == n)))  #227 (line in Coconut source)
    second = lambda m, d: first(m, d) & unsure_of_month(d) & month_known(d)  #229 (line in Coconut source)
    day_known = lambda m: forAll(Day, Day)(  #230 (line in Coconut source)
        lambda d, e: (_coconut_op_U2e_U3d_U3e)((second(m, d) & second(m, e)), (d == e)))  #231 (line in Coconut source)
    await constrain(unsure_of_day(month) & others_unsure(month))  #233 (line in Coconut source)
    await constrain(unsure_of_month(day) & month_known(day))  #234 (line in Coconut source)
    return constrain(day_known(month))  #235 (line in Coconut source)



def test_birthday():  #238 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.Birthday"""  #239 (line in Coconut source)
    assert shown(allSat(_birthday())) == (  #240 (line in Coconut source)
        "Solution #1:\n  birthMonth = Jul :: Month\n  birthDay   = D16 :: Day\n"  #241 (line in Coconut source)
        + "This is the only solution.")  #242 (line in Coconut source)



@do  #246 (line in Coconut source)
@_coconut_lazy_annotated  #247 (line in Coconut source)
async def _lady_and_tigers() -> Symbolic[Unit]:  #247 (line in Coconut source)
    signs = await sBools(["sign1", "sign2", "sign3"])  #248 (line in Coconut source)
    tigers = await sBools(["tiger1", "tiger2", "tiger3"])  #249 (line in Coconut source)
    await constrain((_coconut_op_U2e_U3c_U3d_U3e)(signs[0], tigers[0]))  #250 (line in Coconut source)
    await constrain((_coconut_op_U2e_U3c_U3d_U3e)(signs[1], ~tigers[1]))  #251 (line in Coconut source)
    await constrain((_coconut_op_U2e_U3c_U3d_U3e)(signs[2], tigers[1]))  #252 (line in Coconut source)
    await constrain(pbAtMost(signs, 1))  #253 (line in Coconut source)
    return constrain(pbExactly(tigers, 2))  #254 (line in Coconut source)



def test_lady_and_tigers():  #257 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.LadyAndTigers"""  #258 (line in Coconut source)
    found = unIO(allSat(_lady_and_tigers()))  #259 (line in Coconut source)
    assert extractModels(found) == [(False, False, True, False, True, True),]  #260 (line in Coconut source)



class _coconut_union_Nationality(_coconut.union_base):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Briton], _coconut.typing.Type[Dane], _coconut.typing.Type[Swede], _coconut.typing.Type[Norwegian], _coconut.typing.Type[German]], ...]]'  #263 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Nationality]]'  #263 (line in Coconut source)
    else:  #263 (line in Coconut source)
        _coconut_union_variants = ('Briton', 'Dane', 'Swede', 'Norwegian', 'German')  #263 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Nationality = _coconut.class_named(_coconut_py_str('Nationality'))(_coconut_union_Nationality)  #263 (line in Coconut source)
class Briton(_coconut_union_Nationality, _coconut.collections.namedtuple("Briton", ()), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ()  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)

class Dane(_coconut_union_Nationality, _coconut.collections.namedtuple("Dane", ()), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ()  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)

class Swede(_coconut_union_Nationality, _coconut.collections.namedtuple("Swede", ()), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ()  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

class Norwegian(_coconut_union_Nationality, _coconut.collections.namedtuple("Norwegian", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class German(_coconut_union_Nationality, _coconut.collections.namedtuple("German", ()), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ()  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)



if TYPE_CHECKING:  #263 (line in Coconut source)
    Nationality: _coconut.typing.TypeAlias = Briton | Dane | Swede | Norwegian | German  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    _coconut_union_Nationality.__union_variants__ = (Briton, Dane, Swede, Norwegian, German)  #263 (line in Coconut source)
    _coconut_union_Nationality.__union__ = _coconut_union_Nationality  #263 (line in Coconut source)
    Nationality = _coconut_union_Nationality  #263 (line in Coconut source)

@do  #271 (line in Coconut source)
@_coconut_lazy_annotated  #272 (line in Coconut source)
async def _whose_fish() -> Symbolic[Unit]:  #272 (line in Coconut source)
    """The colors, beverages, pets, and sports are numbers here."""  #273 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], Nationality]  #274 (line in Coconut source)
    nation = uninterpret("nationality", _coconut.Annotated['_coconut.typing.Callable[[int], Nationality]', _coconut_type_expr_5])  #274 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], int]  #275 (line in Coconut source)
    color, drink, pet, sport = [  #275 (line in Coconut source)
        uninterpret(name, _coconut.Annotated['_coconut.typing.Callable[[int], int]', _coconut_type_expr_6])  #276 (line in Coconut source)
        for name in ("color", "beverage", "pet", "sport")]  #277 (line in Coconut source)
    red, green, white, yellow, blue = range(5)  #279 (line in Coconut source)
    tea, coffee, milk, beer, water = range(5)  #280 (line in Coconut source)
    dog, horse, cat, bird, fish = range(5)  #281 (line in Coconut source)
    football, baseball, volleyball, hockey, tennis = range(5)  #282 (line in Coconut source)
    houses = [literal(i) for i in range(1, 6)]  #283 (line in Coconut source)
    some = lambda test: constrain(sAny(test, houses))  #284 (line in Coconut source)
    two = lambda test: constrain(  #285 (line in Coconut source)
        sOr((test(i, j) for i in houses for j in houses if i is not j)))  #286 (line in Coconut source)
    beside = lambda i, j: (i == j + 1) | (j == i + 1)  #288 (line in Coconut source)
    await some(lambda i: ((_coconut_op_U2e_U3d_U3d)(nation(i), Briton())) & (color(i) == red))  #289 (line in Coconut source)
    await some(lambda i: ((_coconut_op_U2e_U3d_U3d)(nation(i), Swede())) & (pet(i) == dog))  #290 (line in Coconut source)
    await some(lambda i: ((_coconut_op_U2e_U3d_U3d)(nation(i), Dane())) & (drink(i) == tea))  #291 (line in Coconut source)
    await two(lambda i, j: (color(i) == green) & (color(j) == white) & (i == j - 1))  #292 (line in Coconut source)
    await some(lambda i: (color(i) == green) & (drink(i) == coffee))  #293 (line in Coconut source)
    await some(lambda i: (sport(i) == football) & (pet(i) == bird))  #294 (line in Coconut source)
    await some(lambda i: (color(i) == yellow) & (sport(i) == baseball))  #295 (line in Coconut source)
    await constrain(drink(literal(3)) == milk)  #296 (line in Coconut source)
    await constrain((_coconut_op_U2e_U3d_U3d)(nation(literal(1)), Norwegian()))  #297 (line in Coconut source)
    await two(lambda i, j: (sport(i) == volleyball) & (pet(j) == cat) & beside(i, j))  #298 (line in Coconut source)
    await two(lambda i, j: (pet(i) == horse) & (sport(j) == baseball) & beside(i, j))  #299 (line in Coconut source)
    await some(lambda i: (sport(i) == tennis) & (drink(i) == beer))  #300 (line in Coconut source)
    await some(lambda i: ((_coconut_op_U2e_U3d_U3d)(nation(i), German())) & (sport(i) == hockey))  #301 (line in Coconut source)
    await two(lambda i, j: ((_coconut_op_U2e_U3d_U3d)(nation(i), Norwegian())) & (color(j) == blue) & beside(i, j))  #302 (line in Coconut source)
    await two(lambda i, j: (sport(i) == volleyball) & (drink(j) == water) & beside(i, j))  #303 (line in Coconut source)
    owner = await free(Nationality, "fishOwner")  #304 (line in Coconut source)
    return some(lambda i: (nation(i) == owner) & (pet(i) == fish))  #305 (line in Coconut source)



def test_whose_fish():  #308 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.Fish"""  #309 (line in Coconut source)
    assert getModelValue("fishOwner", unIO(sat(_whose_fish()))) == Just(German())  #310 (line in Coconut source)
    # and nobody else can be
    assert unIO(sat(_someone_elses_fish())).result == Unsatisfiable(None)  #312 (line in Coconut source)



@do  #315 (line in Coconut source)
@_coconut_lazy_annotated  #316 (line in Coconut source)
async def _someone_elses_fish() -> Symbolic[Unit]:  #316 (line in Coconut source)
    await _whose_fish()  #317 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], bool]  #318 (line in Coconut source)
    return constrain(uninterpret("nobody", _coconut.Annotated['_coconut.typing.Callable[[int], bool]', _coconut_type_expr_7])(literal(0)) & False)  #318 (line in Coconut source)



@do  #321 (line in Coconut source)
@_coconut_lazy_annotated  #322 (line in Coconut source)
async def _queens(n: int) -> Symbolic[SBool]:  #322 (line in Coconut source)
    rows = await mkFreeVars(Word8, n)  #323 (line in Coconut source)
    await constrain(sAll(lambda x: inRange(x, (1, n)), rows))  #324 (line in Coconut source)
    await constrain(distinct(rows))  #325 (line in Coconut source)
    return solve([  #326 (line in Coconut source)
        (rows[i] + (j - i) != rows[j]) & (rows[j] + (j - i) != rows[i])  #327 (line in Coconut source)
        for i in range(n) for j in range(i + 1, n)])  #328 (line in Coconut source)



def test_queens():  #332 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.NQueens"""  #333 (line in Coconut source)
    assert [len(unIO(allSat(_queens(n))).results) for n in range(1, 7)] == [  #334 (line in Coconut source)
        1,  #335 (line in Coconut source)
        0,  #336 (line in Coconut source)
        0,  #337 (line in Coconut source)
        2,  #338 (line in Coconut source)
        10,  #339 (line in Coconut source)
        4]  #340 (line in Coconut source)
    assert shown(allSat(_queens(3))) == "No solutions found."  #342 (line in Coconut source)



_SUDOKU = [  #345 (line in Coconut source)
    "060000010",  #346 (line in Coconut source)
    "000651000",  #347 (line in Coconut source)
    "107000602",  #348 (line in Coconut source)
    "620305094",  #349 (line in Coconut source)
    "003000200",  #350 (line in Coconut source)
    "480907036",  #351 (line in Coconut source)
    "906000408",  #352 (line in Coconut source)
    "000794000",  #353 (line in Coconut source)
    "050000070"]  #354 (line in Coconut source)


@do  #358 (line in Coconut source)
@_coconut_lazy_annotated  #359 (line in Coconut source)
async def _sudoku() -> Symbolic[SBool]:  #359 (line in Coconut source)
    cells = await mkFreeVars(Word8, 81)  #360 (line in Coconut source)
    rows = [cells[i:i + 9] for i in range(0, 81, 9)]  #361 (line in Coconut source)
    await constrain(sAll(lambda x: inRange(x, (1, 9)), cells))  #362 (line in Coconut source)
    await constrain(sAnd(map(distinct, rows)))  #363 (line in Coconut source)
    await constrain(sAnd((distinct(column) for column in zip(*rows))))  #364 (line in Coconut source)
    await constrain(sAnd(  #365 (line in Coconut source)
        (distinct([x for row in rows[i:i + 3] for x in row[j:j + 3]])  #366 (line in Coconut source)
        for i in (0, 3, 6) for j in (0, 3, 6))))  #367 (line in Coconut source)
    return solve([x == int(y) for x, y in zip(cells, "".join(_SUDOKU)) if y != "0"])  #369 (line in Coconut source)



def test_sudoku():  #372 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.Sudoku"""  #373 (line in Coconut source)
    found = unIO(allSat(_sudoku()))  #374 (line in Coconut source)
    assert len(found.results) == 1  #375 (line in Coconut source)
    cells = list(map(int, extractModels(found)[0]))  #376 (line in Coconut source)
    rows = [cells[i:i + 9] for i in range(0, 81, 9)]  #377 (line in Coconut source)
    assert all((sorted(xs) == list(range(1, 10)) for xs in [*rows, *zip(*rows)]))  #378 (line in Coconut source)



class Status(_coconut.NamedTuple("Status", [("time", 'SWord32'), ("flash", 'SBool'), ("where_", 'T.List[SBool]')])):  #381 (line in Coconut source)
    """How much time is gone, and whether the flash light and each person are on the other side."""  #382 (line in Coconut source)


    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('time', 'flash', 'where_')  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        time: SWord32  #381 (line in Coconut source)
        flash: SBool  #381 (line in Coconut source)
        where_: T.List[SBool]  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (time, flash, where_,) = _coconut.data_field_getters(3)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('time', 'flash', 'where_'))  #381 (line in Coconut source)

_TIMES = [1, 2, 5, 10]  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _cross(now: Status, step: (_coconut.typing.Tuple[SBool, SWord8, SWord8])) -> Status:  #388 (line in Coconut source)
    alone, p, q = step  #389 (line in Coconut source)
    time_of = lambda x: select([literal(Word32(t)) for t in _TIMES], literal(Word32(0)), x)  #390 (line in Coconut source)
    here = lambda x: select(now.where_, sFalse, x) == now.flash  #391 (line in Coconut source)
    moved = lambda *people: [  #392 (line in Coconut source)
        ite(sAny(lambda p: p == i, people), ~x, x) for i, x in enumerate(now.where_)]  #393 (line in Coconut source)
    one = Status(now.time + time_of(p), ~now.flash, moved(p))  #395 (line in Coconut source)
    both = Status(now.time + smax(time_of(p), time_of(q)), ~now.flash, moved(p, q))  #396 (line in Coconut source)
    return _coconut_tail_call_of(ite)(alone, ite(here(p), one, now), ite(here(p) & here(q), both, now))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cross)  #388 (line in Coconut source)


@do  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
async def _bridge(n: int) -> Symbolic[SBool]:  #401 (line in Coconut source)
    """Documentation.SBV.Examples.Puzzles.U2Bridge"""  #402 (line in Coconut source)
    alone = await sBools([f"alone{i}" for i in range(n)])  #403 (line in Coconut source)
    first = await mkFreeVars(Word8, n)  #404 (line in Coconut source)
    second = await mkFreeVars(Word8, n)  #405 (line in Coconut source)
    steps = list(zip(alone, first, second))  #406 (line in Coconut source)
    start = Status(literal(Word32(0)), sFalse, [sFalse,] * 4)  #407 (line in Coconut source)
    states = list(scan(_cross, steps, start))[1:]  #408 (line in Coconut source)
    return solve([  #409 (line in Coconut source)
        states[-1].time <= 17,  #410 (line in Coconut source)
        sAnd(states[-1].where_),  #411 (line in Coconut source)
        sAnd((state.flash == side for state, side in zip(states, _cycle([True, False])))),  #412 (line in Coconut source)
        sAll(lambda x: x < 4, [*first, *second]),  #413 (line in Coconut source)
        sAnd(((_coconut_op_U2e_U3d_U3e)(~only, (p < q)) for only, p, q in steps)),  #414 (line in Coconut source)
        sAnd(((_coconut_op_U2e_U3d_U3e)(only, (q == 0)) for only, _, q in steps))])  #415 (line in Coconut source)



def test_bridge():  #419 (line in Coconut source)
    found = unIO(allSat(_bridge(5)))  #420 (line in Coconut source)
    assert len(found.results) == 2  #421 (line in Coconut source)
    # the two slowest cross together, and someone fast is there to bring the light back
    assert all(((x[7], x[12]) == (2, 3) for x in extractModels(found)))  #423 (line in Coconut source)
    assert not unIO(isSatisfiable(_bridge(3)))  #424 (line in Coconut source)



def test_all_solutions():  #427 (line in Coconut source)
    def _coconut_lambda_21(x: SWord8):  #428 (line in Coconut source)
        return x < 3  #428 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_21, None, lambda: {"SWord8": lambda: SWord8})  #428 (line in Coconut source)



    small = _coconut_lambda_21  #428 (line in Coconut source)
    assert shown(allSat(small)).endswith("Found 3 different solutions.")  #429 (line in Coconut source)
    assert sorted(map(int, extractModels(unIO(allSat(small))))) == [0, 1, 2]  #430 (line in Coconut source)
    two = unIO(allSatWith(defaultSMTCfg._replace(allSatMaxModelCount=2), small))  #431 (line in Coconut source)
    assert shown((asTypeOf)(pure(two), IO(lambda: None))).endswith(  #432 (line in Coconut source)
        "Search stopped since model count request was reached.")  #433 (line in Coconut source)
    hidden = defaultSMTCfg._replace(isNonModelVar=((lambda _coconut_obj: _coconut_obj.startswith("_")) if TYPE_CHECKING else _coconut.operator.methodcaller("startswith", "_")))  #435 (line in Coconut source)
    assert len(unIO(allSatWith(hidden, _with_hidden())).results) == 2  #436 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #437 (line in Coconut source)
    f = uninterpret("f", _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_8])  #437 (line in Coconut source)
    # all but the one that's always false
    assert len(unIO(allSat(f(sTrue) | f(sFalse))).results) == 3  #439 (line in Coconut source)



@do  #442 (line in Coconut source)
@_coconut_lazy_annotated  #443 (line in Coconut source)
async def _with_hidden() -> Symbolic[SBool]:  #443 (line in Coconut source)
    x = await sWord8("x")  #444 (line in Coconut source)
    y = await sWord8("_y")  #445 (line in Coconut source)
    return pure((x < 2) & (y < x + 5))  #446 (line in Coconut source)


# The best solutions:



@do  #452 (line in Coconut source)
@_coconut_lazy_annotated  #453 (line in Coconut source)
async def _linear() -> Symbolic[Unit]:  #453 (line in Coconut source)
    x1, x2 = await sReals(["x1", "x2"])  #454 (line in Coconut source)
    await constrain(x1 + x2 <= 10)  #455 (line in Coconut source)
    await constrain(x1 - x2 >= 3)  #456 (line in Coconut source)
    await constrain(5 * x1 + 4 * x2 <= 35)  #457 (line in Coconut source)
    await constrain((x1 >= 0) & (x2 >= 0))  #458 (line in Coconut source)
    return maximize("goal", 5 * x1 + 6 * x2)  #459 (line in Coconut source)



@do  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
async def _extension() -> Symbolic[Unit]:  #463 (line in Coconut source)
    x = await sInteger("x")  #464 (line in Coconut source)
    await maximize("one-x", 1 - x)  #465 (line in Coconut source)
    y = await sReal("y")  #466 (line in Coconut source)
    z = await sReal("z")  #467 (line in Coconut source)
    await constrain((y >= 0) & (z > 5))  #468 (line in Coconut source)
    return minimize("min_y", 2 + y + z)  #469 (line in Coconut source)



@do  #472 (line in Coconut source)
@_coconut_lazy_annotated  #473 (line in Coconut source)
async def _production() -> Symbolic[Unit]:  #473 (line in Coconut source)
    x = await sInteger("X")  #474 (line in Coconut source)
    y = await sInteger("Y")  #475 (line in Coconut source)
    await constrain(50 * x + 24 * y <= 2400)  #476 (line in Coconut source)
    await constrain(30 * x + 33 * y <= 2100)  #477 (line in Coconut source)
    await constrain((x >= 45) & (y >= 5))  #478 (line in Coconut source)
    return maximize("stock", (x + 30 - 75) + (y + 90 - 95))  #479 (line in Coconut source)



@do  #482 (line in Coconut source)
@_coconut_lazy_annotated  #483 (line in Coconut source)
async def _machines() -> Symbolic[Unit]:  #483 (line in Coconut source)
    """Where to run three virtual machines, on servers of different sizes and costs."""  #484 (line in Coconut source)
    bools = await sBools([f"x{i}{j}" for i in (1, 2, 3) for j in (1, 2, 3)])  #485 (line in Coconut source)
    places = [bools[i:i + 3] for i in (0, 3, 6)]  #486 (line in Coconut source)
    await constrain(sAnd(map(pbStronglyMutexed, places)))  #487 (line in Coconut source)
    servers = list(zip(*places))  #488 (line in Coconut source)
    needed = lambda xs: reduce(  #489 (line in Coconut source)
        (_coconut.operator.add), [ite(x, literal(n), literal(0)) for x, n in zip(xs, [100, 50, 15])])  #490 (line in Coconut source)
    await constrain(sAnd((needed(xs) <= n for xs, n in zip(servers, [100, 75, 200]))))  #492 (line in Coconut source)
    used = list(map(sOr, servers))  #493 (line in Coconut source)
    await minimize("noOfServers", reduce((_coconut.operator.add), [oneIf(int, x) for x in used]))  #494 (line in Coconut source)
    return minimize("cost", reduce((_coconut.operator.add), [  #495 (line in Coconut source)
        ite(x, literal(n), literal(0)) for x, n in zip(used, [10, 5, 20])]))  #496 (line in Coconut source)



def test_optimize():  #500 (line in Coconut source)
    """Documentation.SBV.Examples.Optimization"""  #501 (line in Coconut source)
    assert shown(optimize(Lexicographic(), _linear())) == _enclosed("Optimal model:", [  #502 (line in Coconut source)
        "x1   =  47 % 9 :: Real", "x2   =  20 % 9 :: Real", "goal = 355 % 9 :: Real"])  #503 (line in Coconut source)
    assert shown(optimize(Lexicographic(), _production())) == _enclosed("Optimal model:", [  #505 (line in Coconut source)
        "X     = 45 :: Integer", "Y     =  6 :: Integer", "stock =  1 :: Integer"])  #506 (line in Coconut source)
    machines: T.Any = unIO(optimize(Lexicographic(), _machines()))  #508 (line in Coconut source)
    assert getModelObjectives(machines)["noOfServers"].value == 1  #509 (line in Coconut source)
    assert getModelObjectives(machines)["cost"].value == 20  #510 (line in Coconut source)



def test_extension_fields():  #513 (line in Coconut source)
    assert shown(optimize(Independent(), _extension())) == "\n".join(  #514 (line in Coconut source)
        [_enclosed(f'Objective "{name}": Optimal in an extension field:', [  #515 (line in Coconut source)
            "one-x =            oo :: Integer",  #516 (line in Coconut source)
            "min_y = 7.0 + epsilon :: Real"  #517 (line in Coconut source)
        ]) for name in ("one-x", "min_y")])  #518 (line in Coconut source)



class _coconut_union_WeekDay(_coconut.union_base):  #522 (line in Coconut source)
    __slots__ = ()  #522 (line in Coconut source)
    if TYPE_CHECKING:  #522 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mon], _coconut.typing.Type[Tue], _coconut.typing.Type[Wed], _coconut.typing.Type[Thu], _coconut.typing.Type[Fri], _coconut.typing.Type[Sat_], _coconut.typing.Type[Sun]], ...]]'  #522 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WeekDay]]'  #522 (line in Coconut source)
    else:  #522 (line in Coconut source)
        _coconut_union_variants = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat_', 'Sun')  #522 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WeekDay = _coconut.class_named(_coconut_py_str('WeekDay'))(_coconut_union_WeekDay)  #522 (line in Coconut source)
class Mon(_coconut_union_WeekDay, _coconut.collections.namedtuple("Mon", ()), _coconut.union_variant):  #523 (line in Coconut source)
    __slots__ = ()  #523 (line in Coconut source)
    _coconut_is_data = True  #523 (line in Coconut source)
    __match_args__ = ()  #523 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #523 (line in Coconut source)
    def __eq__(self, other):  #523 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #523 (line in Coconut source)
    def __hash__(self):  #523 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #523 (line in Coconut source)
    if not TYPE_CHECKING:  #523 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #523 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #523 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #523 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #523 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #523 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #523 (line in Coconut source)

class Tue(_coconut_union_WeekDay, _coconut.collections.namedtuple("Tue", ()), _coconut.union_variant):  #524 (line in Coconut source)
    __slots__ = ()  #524 (line in Coconut source)
    _coconut_is_data = True  #524 (line in Coconut source)
    __match_args__ = ()  #524 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #524 (line in Coconut source)
    def __eq__(self, other):  #524 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #524 (line in Coconut source)
    def __hash__(self):  #524 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #524 (line in Coconut source)
    if not TYPE_CHECKING:  #524 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #524 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #524 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #524 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #524 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #524 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #524 (line in Coconut source)

class Wed(_coconut_union_WeekDay, _coconut.collections.namedtuple("Wed", ()), _coconut.union_variant):  #525 (line in Coconut source)
    __slots__ = ()  #525 (line in Coconut source)
    _coconut_is_data = True  #525 (line in Coconut source)
    __match_args__ = ()  #525 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #525 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #525 (line in Coconut source)
    def __eq__(self, other):  #525 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #525 (line in Coconut source)
    def __hash__(self):  #525 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #525 (line in Coconut source)
    if not TYPE_CHECKING:  #525 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #525 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #525 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #525 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #525 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #525 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #525 (line in Coconut source)

class Thu(_coconut_union_WeekDay, _coconut.collections.namedtuple("Thu", ()), _coconut.union_variant):  #526 (line in Coconut source)
    __slots__ = ()  #526 (line in Coconut source)
    _coconut_is_data = True  #526 (line in Coconut source)
    __match_args__ = ()  #526 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #526 (line in Coconut source)
    def __eq__(self, other):  #526 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #526 (line in Coconut source)
    def __hash__(self):  #526 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #526 (line in Coconut source)
    if not TYPE_CHECKING:  #526 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #526 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #526 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #526 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #526 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #526 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #526 (line in Coconut source)

class Fri(_coconut_union_WeekDay, _coconut.collections.namedtuple("Fri", ()), _coconut.union_variant):  #527 (line in Coconut source)
    __slots__ = ()  #527 (line in Coconut source)
    _coconut_is_data = True  #527 (line in Coconut source)
    __match_args__ = ()  #527 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #527 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #527 (line in Coconut source)
    def __eq__(self, other):  #527 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #527 (line in Coconut source)
    def __hash__(self):  #527 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #527 (line in Coconut source)
    if not TYPE_CHECKING:  #527 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #527 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #527 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #527 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #527 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #527 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #527 (line in Coconut source)

class Sat_(_coconut_union_WeekDay, _coconut.collections.namedtuple("Sat_", ()), _coconut.union_variant):  #528 (line in Coconut source)
    __slots__ = ()  #528 (line in Coconut source)
    _coconut_is_data = True  #528 (line in Coconut source)
    __match_args__ = ()  #528 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #528 (line in Coconut source)
    def __eq__(self, other):  #528 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #528 (line in Coconut source)
    def __hash__(self):  #528 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #528 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #528 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #528 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #528 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #528 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #528 (line in Coconut source)

class Sun(_coconut_union_WeekDay, _coconut.collections.namedtuple("Sun", ()), _coconut.union_variant):  #529 (line in Coconut source)
    __slots__ = ()  #529 (line in Coconut source)
    _coconut_is_data = True  #529 (line in Coconut source)
    __match_args__ = ()  #529 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #529 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #529 (line in Coconut source)
    def __eq__(self, other):  #529 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #529 (line in Coconut source)
    def __hash__(self):  #529 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #529 (line in Coconut source)
    if not TYPE_CHECKING:  #529 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #529 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #529 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #529 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #529 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #529 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #529 (line in Coconut source)



if TYPE_CHECKING:  #522 (line in Coconut source)
    WeekDay: _coconut.typing.TypeAlias = Mon | Tue | Wed | Thu | Fri | Sat_ | Sun  #522 (line in Coconut source)
else:  #522 (line in Coconut source)
    _coconut_union_WeekDay.__union_variants__ = (Mon, Tue, Wed, Thu, Fri, Sat_, Sun)  #522 (line in Coconut source)
    _coconut_union_WeekDay.__union__ = _coconut_union_WeekDay  #522 (line in Coconut source)
    WeekDay = _coconut_union_WeekDay  #522 (line in Coconut source)

@do  #532 (line in Coconut source)
@_coconut_lazy_annotated  #533 (line in Coconut source)
async def _almost_weekend() -> Symbolic[Unit]:  #533 (line in Coconut source)
    day = await free(WeekDay, "almostWeekend")  #534 (line in Coconut source)
    await constrain(sNot(sElem(day, [Sat_(), Sun()])))  #535 (line in Coconut source)
    return maximize("last-day", day)  #536 (line in Coconut source)



def test_best_day():  #539 (line in Coconut source)
    """Documentation.SBV.Examples.Optimization.Enumerate"""  #540 (line in Coconut source)
    assert shown(optimize(Lexicographic(), _almost_weekend())) == _enclosed("Optimal model:", [  #541 (line in Coconut source)
        "almostWeekend            = Fri :: WeekDay",  #542 (line in Coconut source)
        "WeekDayAsWord8(last-day) =   4 :: Word8",  #543 (line in Coconut source)
        "last-day                 = Fri :: WeekDay"])  #544 (line in Coconut source)



@do  #548 (line in Coconut source)
@_coconut_lazy_annotated  #549 (line in Coconut source)
async def _two_goals() -> Symbolic[Unit]:  #549 (line in Coconut source)
    x, y = await sWord8s(["x", "y"])  #550 (line in Coconut source)
    await constrain((x < 4) & (y < 4) & (x + y <= 4))  #551 (line in Coconut source)
    await maximize("x", x)  #552 (line in Coconut source)
    return maximize("y", y)  #553 (line in Coconut source)



def test_pareto():  #556 (line in Coconut source)
    found: T.Any = unIO(optimize(Pareto(), _two_goals()))  #557 (line in Coconut source)
    assert sorted((tuple(map(int, fromJust(extractModel(x)))) for x in found.results)) == [  #558 (line in Coconut source)
        (1, 3), (2, 2), (3, 1)]  #559 (line in Coconut source)
    limited = shown(optimize(Pareto(Just(1)), _two_goals()))  #561 (line in Coconut source)
    assert limited.startswith("Pareto front #1: Optimal model:\n  x = ")  #562 (line in Coconut source)
    assert limited.endswith(  #563 (line in Coconut source)
        "\n*** Note: Pareto-front extraction was terminated as requested by the user."  #564 (line in Coconut source)
        + "\n***       There might be many other results!")  #565 (line in Coconut source)



@do  #569 (line in Coconut source)
@_coconut_lazy_annotated  #570 (line in Coconut source)
async def _preferences() -> Symbolic[Unit]:  #570 (line in Coconut source)
    x = await sInteger("x")  #571 (line in Coconut source)
    y = await sInteger("y")  #572 (line in Coconut source)
    await constrain((x >= 0) & (y >= 0) & (x + y == 10))  #573 (line in Coconut source)
    await softConstrain(x > 100)  #574 (line in Coconut source)
    return softConstrain(y == 3)  #575 (line in Coconut source)



def test_soft_constraints():  #578 (line in Coconut source)
    assert unIO(isSatisfiable(_preferences()))  #579 (line in Coconut source)


# What can go wrong:



@_coconut_tco  #585 (line in Coconut source)
def _checked_division(x: T.Any, y: T.Any) -> T.Any:  #585 (line in Coconut source)
    return _coconut_tail_call_of(sAssert)("Divisor should not be 0", y != 0, sDiv(x, y))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_division)  #585 (line in Coconut source)


def test_safe():  #589 (line in Coconut source)
    """Documentation.SBV.Examples.Misc.NoDiv0"""  #590 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def _coconut_lambda_22(x: SInt32, y: SInt32):  #591 (line in Coconut source)
        return _coconut_tail_call_of(_checked_division)(x, y)  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_22, None, lambda: {"SInt32": lambda: SInt32})  #591 (line in Coconut source)



    assert shown(safe(_coconut_lambda_22)) == (  #591 (line in Coconut source)
        "[Divisor should not be 0: Violated. Model:\n  s0 = 0 :: Int32\n  s1 = 0 :: Int32]")  #592 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    def _coconut_lambda_23(x: SInt32, y: SInt32):  #594 (line in Coconut source)
        return _coconut_tail_call_of(ite)(y == 0, literal(Int32(3)), _checked_division(x, y))  #595 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_23, None, lambda: {"SInt32": lambda: SInt32})  #594 (line in Coconut source)



    guarded = unIO(safe(_coconut_lambda_23))  #594 (line in Coconut source)
    assert show(guarded) == "[Divisor should not be 0: No violations detected]"  #597 (line in Coconut source)
    assert all(map(isSafe, guarded))  #598 (line in Coconut source)


# Queries:



@do  #604 (line in Coconut source)
@_coconut_lazy_annotated  #605 (line in Coconut source)
async def _conflict() -> Symbolic[T.List[str]]:  #605 (line in Coconut source)
    a = await sInteger("a")  #606 (line in Coconut source)
    b = await sInteger("b")  #607 (line in Coconut source)
    await namedConstraint("less than 5", a < 5)  #608 (line in Coconut source)
    await namedConstraint("more than 10", a > 10)  #609 (line in Coconut source)
    await namedConstraint("irrelevant", a > b)  #610 (line in Coconut source)
    answer = await query(checkSat)  #611 (line in Coconut source)
    assert answer == Unsat()  #612 (line in Coconut source)
    return query(getUnsatCore)  #613 (line in Coconut source)



def test_unsat_core():  #616 (line in Coconut source)
    """Documentation.SBV.Examples.Queries.UnsatCore"""  #617 (line in Coconut source)
    assert unIO(runSMT(_conflict())) == ["less than 5", "more than 10"]  #618 (line in Coconut source)



@do  #621 (line in Coconut source)
@_coconut_lazy_annotated  #622 (line in Coconut source)
async def _cases() -> Symbolic[(_coconut.typing.Tuple[str, int])]:  #622 (line in Coconut source)
    x = await sInteger("x")  #623 (line in Coconut source)
    await constrain(x == 10)  #624 (line in Coconut source)
    found = await caseSplit(True, [("negative", x < 0), ("less than 8", x < 8)])  #625 (line in Coconut source)
    value = await getValue(x)  #626 (line in Coconut source)
    return pure((T.cast(T.Any, found).x[0], value))  #627 (line in Coconut source)



def test_case_split(capsys: T.Any):  #630 (line in Coconut source)
    """Documentation.SBV.Examples.Queries.CaseSplit"""  #631 (line in Coconut source)
    assert unIO(runSMT(_cases())) == ("Coverage", 10)  #632 (line in Coconut source)
    assert capsys.readouterr().out.splitlines() == [  #633 (line in Coconut source)
        "Case negative: Starting",  #634 (line in Coconut source)
        "Case negative: Unsatisfiable",  #635 (line in Coconut source)
        "Case less than 8: Starting",  #636 (line in Coconut source)
        "Case less than 8: Unsatisfiable",  #637 (line in Coconut source)
        "Case Coverage: Starting",  #638 (line in Coconut source)
        "Case Coverage: Satisfiable"]  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_case_split)  #630 (line in Coconut source)


@do  #643 (line in Coconut source)
@_coconut_lazy_annotated  #644 (line in Coconut source)
async def _guess(secret: int, low: int, high: int) -> Query[T.List[int]]:  #644 (line in Coconut source)
    """Find a number, which is always between two others, by asking for one in the middle."""  #645 (line in Coconut source)
    middle = (low + high) // 2  #646 (line in Coconut source)
    found = await guess_between(low, high)  #647 (line in Coconut source)
    assert low <= found <= high  #648 (line in Coconut source)
    return pure([middle,]) if middle == secret else _guess(  #649 (line in Coconut source)
        secret, *((middle + 1, high) if middle < secret else (low, middle - 1))  #650 (line in Coconut source)
        ).__fmap__(lambda more: [middle, *more])  #651 (line in Coconut source)



@do  #654 (line in Coconut source)
@_coconut_lazy_annotated  #655 (line in Coconut source)
async def guess_between(low: int, high: int) -> Query[int]:  #655 (line in Coconut source)
    await push(1)  #656 (line in Coconut source)
    x = await sInteger("guess")  #657 (line in Coconut source)
    await constrain((x >= low) & (x <= high))  #658 (line in Coconut source)
    answer = await checkSat  #659 (line in Coconut source)
    assert answer == Sat()  #660 (line in Coconut source)
    value = await getValue(x)  #661 (line in Coconut source)
    await pop(1)  #662 (line in Coconut source)
    return pure(value)  #663 (line in Coconut source)



@do  #666 (line in Coconut source)
@_coconut_lazy_annotated  #667 (line in Coconut source)
async def _levels() -> Symbolic[T.Any]:  #667 (line in Coconut source)
    x = await sInteger("x")  #668 (line in Coconut source)
    await constrain(x > 3)  #669 (line in Coconut source)
    inside = await inNewAssertionStack(((bind)(constrain(x < 4), (lambda _: checkSat))))  #670 (line in Coconut source)
    depth = await getAssertionStackDepth  #671 (line in Coconut source)
    after = await checkSat  #672 (line in Coconut source)
    small = await checkSatAssuming([x < 3,])  #673 (line in Coconut source)
    again = await checkSat  #674 (line in Coconut source)
    return pure([inside, depth, after, small, again])  #675 (line in Coconut source)



def test_queries():  #678 (line in Coconut source)
    assert unIO(runSMT(_guess(42, 1, 100))) == [50, 25, 37, 43, 40, 41, 42]  #679 (line in Coconut source)
    assert unIO(runSMT(_levels())) == [Unsat(), 0, Sat(), Unsat(), Sat()]  #680 (line in Coconut source)
    assert "no solution to look at" in str(raised(lambda: unIO(runSMT(  #681 (line in Coconut source)
        sInteger("x").__bind__(getValue)))))  #682 (line in Coconut source)


# Tools:



class Pair(_coconut.NamedTuple("Pair", [("x", 'SInteger'), ("y", 'SInteger')])):  #689 (line in Coconut source)
    __slots__ = ()  #689 (line in Coconut source)
    _coconut_is_data = True  #689 (line in Coconut source)
    __match_args__ = ('x', 'y')  #689 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #689 (line in Coconut source)
    def __eq__(self, other):  #689 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #689 (line in Coconut source)
    def __hash__(self):  #689 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #689 (line in Coconut source)
    if not TYPE_CHECKING:  #689 (line in Coconut source)
        x: SInteger  #689 (line in Coconut source)
        y: SInteger  #689 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #689 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #689 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #689 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #689 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #689 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #689 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #689 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #689 (line in Coconut source)


@_coconut_tco  #692 (line in Coconut source)
def _steps(a: Pair, b: Pair) -> SBool:  #692 (line in Coconut source)
    return _coconut_tail_call_of(sOr)([  #692 (line in Coconut source)
        (b.x == a.x + 2) & (b.y == a.y),  #693 (line in Coconut source)
        (b.x == a.x) & (b.y == a.y - 4)])  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #692 (line in Coconut source)


def test_bounded_model_checking(capsys: T.Any):  #698 (line in Coconut source)
    """Documentation.SBV.Examples.ProofTools.BMC"""  #699 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_refs_0):  #700 (line in Coconut source)
        if TYPE_CHECKING:  #700 (line in Coconut source)
            y = _coconut.typing.cast(_coconut.typing.Any, None)  #700 (line in Coconut source)
        else:  #704 (line in Coconut source)
            try: y = _coconut_lambda_refs_0()[0]()  #704 (line in Coconut source)
            except _coconut.NameError: pass  #704 (line in Coconut source)
        def _coconut_lambda_24(s: Pair):  #704 (line in Coconut source)
            return (s.x == 0) & (s.y == y)  #704 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_24, None,  #700 (line in Coconut source)
            lambda: {"Pair": lambda: Pair})  #704 (line in Coconut source)




        return _coconut_lambda_24  #700 (line in Coconut source)
    search = lambda y: bmcCover(  #700 (line in Coconut source)
        Just(10),  #701 (line in Coconut source)
        True,  #702 (line in Coconut source)
        pure(()),  #703 (line in Coconut source)
        (_coconut_lambda_builder_0(TYPE_CHECKING or (lambda: (lambda: y, )))),  #704 (line in Coconut source)
        _steps,  #705 (line in Coconut source)
        lambda s: s.x == s.y)  #706 (line in Coconut source)
    found: T.Any = unIO(search(10))  #708 (line in Coconut source)
    steps, path = found.x  #709 (line in Coconut source)
    assert steps == 3 and [tuple(s) for s in path][0] == (0, 10)  #710 (line in Coconut source)
    assert path[-1].x == path[-1].y == 2  #711 (line in Coconut source)
    assert capsys.readouterr().out.splitlines() == [  #712 (line in Coconut source)
        *(f"BMC Cover: Iteration: {i}" for i in range(4)),  #713 (line in Coconut source)
        "BMC Cover: Satisfying state found at iteration 3"]  #714 (line in Coconut source)
    assert show(unIO(search(11))) == (  #716 (line in Coconut source)
        'Left "BMC Cover limit of 10 reached. Cover can\'t be established."')  #717 (line in Coconut source)
    def _coconut_lambda_25(s: Pair):  #723 (line in Coconut source)
        return (s.x == 0) & (s.y == 1)  #723 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_25, None,  #719 (line in Coconut source)
        lambda: {"Pair": lambda: Pair})  #723 (line in Coconut source)



    refuted: T.Any = unIO(bmcRefute(  #719 (line in Coconut source)
        nothing,  #720 (line in Coconut source)
        False,  #721 (line in Coconut source)
        pure(()),  #722 (line in Coconut source)
        (_coconut_lambda_25),  #723 (line in Coconut source)
        _steps,  #724 (line in Coconut source)
        lambda s: s.y > -10))  #725 (line in Coconut source)
    assert refuted.x[0] == 3, TYPE_CHECKING or _coconut_assert_msg('refuted.x[0] == 3', 'refuted.x[0]', refuted.x[0])  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounded_model_checking)  #698 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def _proof(trans: T.Any, more: T.Any) -> str:  #730 (line in Coconut source)
    def _coconut_lambda_26(s: Pair):  #733 (line in Coconut source)
        return (s.x == 0) & (s.y == 1)  #733 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_26, None,  #730 (line in Coconut source)
        lambda: {"Pair": lambda: Pair})  #733 (line in Coconut source)



    return _coconut_tail_call_of(shown)(induct(  #730 (line in Coconut source)
        False,  #731 (line in Coconut source)
        pure(()),  #732 (line in Coconut source)
        (_coconut_lambda_26),  #733 (line in Coconut source)
        trans,  #734 (line in Coconut source)
        more,  #735 (line in Coconut source)
        lambda s: s.y >= 1,  #736 (line in Coconut source)
        const((True, True))))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_proof)  #730 (line in Coconut source)


def test_induction():  #741 (line in Coconut source)
    """Documentation.SBV.Examples.ProofTools.Strengthen"""  #742 (line in Coconut source)
    first = lambda s, t: (t.x == s.x + 1) & (t.y == s.y + s.x)  #743 (line in Coconut source)
    second = lambda s, t: (t.x == s.x + s.y) & (t.y == s.y + s.x)  #744 (line in Coconut source)
    positive = ("x >= 0", lambda s: s.x >= 0)  #745 (line in Coconut source)
    assert _proof(first, []).startswith(  #746 (line in Coconut source)
        "Failed while establishing consecution.\nCounter-example to inductiveness:\n  (Pair (-")  #747 (line in Coconut source)
    assert _proof(first, [positive,]) == QED  #749 (line in Coconut source)
    assert _proof(second, [positive,]).startswith(  #750 (line in Coconut source)
        'Failed while establishing consecution for strengthening "x >= 0".')  #751 (line in Coconut source)
    assert _proof(second, [("both", lambda s: (s.x >= 0) & (s.y >= 1)),]) == QED  #753 (line in Coconut source)



def test_ranges():  #756 (line in Coconut source)
    """The examples of Data.SBV.Tools.Range"""  #757 (line in Coconut source)
    found = lambda goal: shown(ranges(goal))  #758 (line in Coconut source)
    def _coconut_lambda_27(x: SInteger):  #759 (line in Coconut source)
        return False  #759 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_27, None, lambda: {"SInteger": lambda: SInteger})  #759 (line in Coconut source)



    assert found(_coconut_lambda_27) == "[]"  #759 (line in Coconut source)
    def _coconut_lambda_28(x: SInteger):  #760 (line in Coconut source)
        return True  #760 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_28, None, lambda: {"SInteger": lambda: SInteger})  #760 (line in Coconut source)



    assert found(_coconut_lambda_28) == "[(-oo,oo)]"  #760 (line in Coconut source)
    @_coconut_tco  #761 (line in Coconut source)
    def _coconut_lambda_29(x: SInteger):  #762 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([x <= 120, x >= -12, x != 3])  #762 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_29, None,  #761 (line in Coconut source)
        lambda: {"SInteger": lambda: SInteger})  #762 (line in Coconut source)



    assert (  #761 (line in Coconut source)
        found(_coconut_lambda_29)  #762 (line in Coconut source)
        == "[[-12,3),(3,120]]")  #763 (line in Coconut source)
    @_coconut_tco  #765 (line in Coconut source)
    def _coconut_lambda_30(x: SInteger):  #765 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([x <= 75, x >= 5, x != 6, x != 67])  #765 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_30, None, lambda: {"SInteger": lambda: SInteger})  #765 (line in Coconut source)



    assert found(_coconut_lambda_30) == (  #765 (line in Coconut source)
        "[[5,6),(6,67),(67,75]]")  #766 (line in Coconut source)
    @_coconut_tco  #768 (line in Coconut source)
    def _coconut_lambda_31(x: SInteger):  #768 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([x <= 75, x != 3, x != 67])  #768 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_31, None, lambda: {"SInteger": lambda: SInteger})  #768 (line in Coconut source)



    assert found(_coconut_lambda_31) == (  #768 (line in Coconut source)
        "[(-oo,3),(3,67),(67,75]]")  #769 (line in Coconut source)
    @_coconut_tco  #771 (line in Coconut source)
    def _coconut_lambda_32(x: SInt8):  #771 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([x <= 7, x != 6])  #771 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_32, None, lambda: {"SInt8": lambda: SInt8})  #771 (line in Coconut source)



    assert found(_coconut_lambda_32) == "[[-128,6),(6,7]]"  #771 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    def _coconut_lambda_33(x: SReal):  #772 (line in Coconut source)
        return _coconut_tail_call_of(sAnd)([x > Fraction(5, 2), x != 15])  #772 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_33, None, lambda: {"SReal": lambda: SReal})  #772 (line in Coconut source)



    assert found(_coconut_lambda_33) == (  #772 (line in Coconut source)
        "[(2.5,15.0),(15.0,oo)]")  #773 (line in Coconut source)



def test_overflow():  #777 (line in Coconut source)
    """The examples of Data.SBV.Tools.Overflow"""  #778 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    def _coconut_lambda_34(x: SWord16, y: SWord16):  #780 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(bvAddO(x, y), (x + y < smin(x, y)))  #780 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_34, None,  #779 (line in Coconut source)
        lambda: {"SWord16": lambda: SWord16})  #780 (line in Coconut source)



    assert (  #779 (line in Coconut source)
        proved(_coconut_lambda_34)  #780 (line in Coconut source)
        == QED)  #781 (line in Coconut source)
    @_coconut_tco  #783 (line in Coconut source)
    def _coconut_lambda_35(x: SWord8, y: SWord8):  #783 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))(bvSubO(x, y), (x < y))  #783 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_35, None, lambda: {"SWord8": lambda: SWord8})  #783 (line in Coconut source)



    assert proved(_coconut_lambda_35) == QED  #783 (line in Coconut source)
    @_coconut_tco  #784 (line in Coconut source)
    def _coconut_lambda_36(x: SInt8, y: SInt8):  #784 (line in Coconut source)
        return _coconut_tail_call_of(bvDivO)(x, y)  #784 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_36, None, lambda: {"SInt8": lambda: SInt8})  #784 (line in Coconut source)



    assert shown(allSat(_coconut_lambda_36)) == (  #784 (line in Coconut source)
        "Solution #1:\n  s0 = -128 :: Int8\n  s1 =   -1 :: Int8\nThis is the only solution.")  #785 (line in Coconut source)
    @_coconut_tco  #787 (line in Coconut source)
    def _coconut_lambda_37(x: SInt16):  #787 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U3e))((x == -32768), bvNegO(x))  #787 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_37, None, lambda: {"SInt16": lambda: SInt16})  #787 (line in Coconut source)



    assert proved(_coconut_lambda_37) == QED  #787 (line in Coconut source)
    assert list(map(  #788 (line in Coconut source)
        lambda k: show(sFromIntegralO(Word8, literal(Int16(k)))), [256, -2, 2]  #789 (line in Coconut source)
        )) == [  #790 (line in Coconut source)
        "(0 :: SWord8,(False :: SBool,True :: SBool))",  #791 (line in Coconut source)
        "(254 :: SWord8,(True :: SBool,False :: SBool))",  #792 (line in Coconut source)
        "(2 :: SWord8,(False :: SBool,False :: SBool))"]  #793 (line in Coconut source)
    @_coconut_tco  #795 (line in Coconut source)
    def _coconut_lambda_38(x: SInt32):  #795 (line in Coconut source)
        return _coconut_tail_call_of(sEqual)(  #795 (line in Coconut source)
            sFromIntegralO(int, x), (sFromIntegral(int, x), (sFalse, sFalse)))  #796 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_38, None, lambda: {"SInt32": lambda: SInt32})  #795 (line in Coconut source)



    assert proved(  #795 (line in Coconut source)
        _coconut_lambda_38) == QED  #797 (line in Coconut source)
    @_coconut_tco  #798 (line in Coconut source)
    def _coconut_lambda_39(x: SWord8):  #798 (line in Coconut source)
        return _coconut_tail_call_of(ite)(x < 100, (_coconut_op_U2b_U21)(x, 100), x)  #798 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_39, None, lambda: {"SWord8": lambda: SWord8})  #798 (line in Coconut source)



    assert show(unIO(safe(_coconut_lambda_39))) == (  #798 (line in Coconut source)
        "[Word8 addition overflows: No violations detected]")  #799 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    def _coconut_lambda_40(x: SWord8):  #801 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2a_U21))(x, 2)  #801 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_40, None, lambda: {"SWord8": lambda: SWord8})  #801 (line in Coconut source)



    assert show(unIO(safe(_coconut_lambda_40))).startswith(  #801 (line in Coconut source)
        "[Word8 multiplication overflows: Violated. Model:")  #802 (line in Coconut source)
    @_coconut_tco  #804 (line in Coconut source)
    def _coconut_lambda_41(x: SWord8):  #804 (line in Coconut source)
        return _coconut_tail_call_of(sFromIntegralChecked)(Int16, x)  #804 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_41, None, lambda: {"SWord8": lambda: SWord8})  #804 (line in Coconut source)



    assert [isSafe(x) for x in unIO(safe(_coconut_lambda_41))] == (  #804 (line in Coconut source)
        [True, True])  #805 (line in Coconut source)



@pytest.mark.parametrize("a", [-4, -3, -1, 0, 1, 2, 3])  #809 (line in Coconut source)
@_coconut_lazy_annotated  #810 (line in Coconut source)
def test_multiplication_overflow(a: int):  #810 (line in Coconut source)
    small: T.Any = KBounded(True, 3)  #811 (line in Coconut source)
    wrong = [not -4 <= a * b <= 3 for b in range(-4, 4)]  #812 (line in Coconut source)
    assert [  #813 (line in Coconut source)
        unliteral(check(literalOf(small, a), literalOf(small, b)))  #814 (line in Coconut source)
        for check in (bvMulO, signedMulOverflow) for b in range(-4, 4)  #815 (line in Coconut source)
        ] == wrong * 2  #816 (line in Coconut source)



_field = lambda x, y: pMult(x, y, [8, 4, 3, 1, 0])  #819 (line in Coconut source)


def test_polynomials():  #822 (line in Coconut source)
    assert showPoly(polynomial(Word8, [7, 4, 1, 0])) == "x^7 + x^4 + x + 1"  #823 (line in Coconut source)
    assert showPolynomial(True, Word16(5)) == "x^2 + 1 :: GF(2^16)"  #824 (line in Coconut source)
    # Rijndael's field
    assert _field(Word8(0x57), Word8(0x83)) == 0xC1  #826 (line in Coconut source)
    assert _field(Word8(0x53), Word8(0xCA)) == 1  #827 (line in Coconut source)
    def _coconut_lambda_42(x: SWord8, y: SWord8):  #828 (line in Coconut source)
        return _field(x, y) == _field(y, x)  #828 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_42, None, lambda: {"SWord8": lambda: SWord8})  #828 (line in Coconut source)



    assert proved(_coconut_lambda_42) == QED  #828 (line in Coconut source)
    assert proved(_distributive()) == QED  #829 (line in Coconut source)
    @_coconut_tco  #830 (line in Coconut source)
    def _coconut_lambda_43(x: SWord8, y: SWord8):  #830 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3e))((y != 0), (_together(y, *pDivMod(x, y)) == x))  #830 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_43, None, lambda: {"SWord8": lambda: SWord8})  #830 (line in Coconut source)



    assert proved(_coconut_lambda_43) == (  #830 (line in Coconut source)
        QED)  #831 (line in Coconut source)



@do  #835 (line in Coconut source)
@_coconut_lazy_annotated  #836 (line in Coconut source)
async def _distributive() -> Symbolic[SBool]:  #836 (line in Coconut source)
    """That products distribute over sums, in the field with 16 elements."""  #837 (line in Coconut source)
    x, y, z = await mkFreeVars(T.cast(T.Any, KBounded(False, 4)), 3)  #838 (line in Coconut source)
    times = lambda a, b: pMult(a, b, [4, 1, 0])  #839 (line in Coconut source)
    return pure(times(x, pAdd(y, z)) == pAdd(times(x, y), times(x, z)))  #840 (line in Coconut source)



@_coconut_tco  #843 (line in Coconut source)
def _together(  #843 (line in Coconut source)
    y: T.Any,  #844 (line in Coconut source)
    quotient: T.Any,  #845 (line in Coconut source)
    rest: T.Any  #846 (line in Coconut source)
    ) -> T.Any:  #847 (line in Coconut source)
    return _coconut_tail_call_of(pAdd)(pMult(y, quotient, []), rest)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #843 (line in Coconut source)


def test_checksum():  #850 (line in Coconut source)
    # USB's five bits, as in Documentation.SBV.Examples.CodeGeneration.CRC_USB5
    checked = crc(5, literal(Word16(0x0123)), literal(Word16(0x0025)))  #852 (line in Coconut source)
    assert unliteral(checked) == _plain_checksum(5, 0x0123, 16, 0x05)  #853 (line in Coconut source)



@_coconut_tco  #856 (line in Coconut source)
def _plain_checksum(n: int, message: int, size: int, divisor: int) -> int:  #856 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #856 (line in Coconut source)
        lambda now, i: (now ^ ((divisor | 1 << n) << i - n)) if now >> i & 1 else now,  #857 (line in Coconut source)
        reversed(range(n, size + n)),  #858 (line in Coconut source)
        message << n)  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_checksum)  #856 (line in Coconut source)


@do  #863 (line in Coconut source)
@_coconut_lazy_annotated  #864 (line in Coconut source)
async def _written_tree() -> Symbolic[SBool]:  #864 (line in Coconut source)
    place: T.Any = KBounded(False, 3)  #865 (line in Coconut source)
    tree: T.Any = mkSTree(place, await mkFreeVars(Word8, 8))  #866 (line in Coconut source)
    i = await free(place, "i")  #867 (line in Coconut source)
    j = await free(place, "j")  #868 (line in Coconut source)
    x = await sWord8("x")  #869 (line in Coconut source)
    return pure(  #870 (line in Coconut source)
        readSTree(writeSTree(tree, i, x), j) == ite(i == j, x, readSTree(tree, j)))  #871 (line in Coconut source)



def test_symbolic_trees():  #875 (line in Coconut source)
    assert proved(_written_tree()) == QED  #876 (line in Coconut source)
    assert "Required 8 elements" in str(  #877 (line in Coconut source)
        raised(lambda: mkSTree(T.cast(T.Any, KBounded(False, 3)), [])))  #878 (line in Coconut source)


# Solvers:



_z3 = pytest.mark.skipif(shutil.which("z3") is None, reason="Z3 isn't installed")  #885 (line in Coconut source)


def test_script():  #888 (line in Coconut source)
    def _coconut_lambda_44(x: SWord8):  #889 (line in Coconut source)
        return x + 1 > x  #889 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_44, None, lambda: {"SWord8": lambda: SWord8})  #889 (line in Coconut source)



    script = unIO(generateSMTBenchmarkProof(_coconut_lambda_44))  #889 (line in Coconut source)
    assert (  #890 (line in Coconut source)
        "(declare-const s0 (_ BitVec 8))" in script  #891 (line in Coconut source)
        or "(declare-fun s0 () (_ BitVec 8))" in script)  #892 (line in Coconut source)
    assert script.endswith("(check-sat)\n(get-model)\n")  #894 (line in Coconut source)



@_z3  #897 (line in Coconut source)
def test_z3():  #898 (line in Coconut source)
    def _coconut_lambda_45(x: SWord8, y: SWord8):  #899 (line in Coconut source)
        return x + y == y + x  #899 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_45, None, lambda: {"SWord8": lambda: SWord8})  #899 (line in Coconut source)



    assert show(unIO(proveWith(z3, _coconut_lambda_45))) == QED  #899 (line in Coconut source)
    def _coconut_lambda_46(x: SInteger):  #900 (line in Coconut source)
        return x * x == 49  #900 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_46, None, lambda: {"SInteger": lambda: SInteger})  #900 (line in Coconut source)



    assert unIO(isSatisfiableWith(z3, _coconut_lambda_46))  #900 (line in Coconut source)
