#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac781523

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../prelude-source/tests/test_lens3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the lens modules of particular types: Data.*.Lens, Numeric.Lens, System.*.Lens, and Control.Exception.Lens."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import cmath  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import error  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude.Control.Exception import evaluate  #7 (line in Coconut source)
from prelude.Control.Exception import throwIO  #7 (line in Coconut source)
from prelude.Control.Exception import DivideByZero  #7 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #7 (line in Coconut source)
from prelude.Control.Exception.Lens import exception  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import catching  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import catching_  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import handling  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import trying  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import trying_  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import throwingM  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import _ErrorCall  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import _DivideByZero  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import _ArithException  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import _IOException  #8 (line in Coconut source)
from prelude.Control.Exception.Lens import _AssertionFailed  #8 (line in Coconut source)
from prelude.Control.Lens import from_  #22 (line in Coconut source)
from prelude.Control.Lens import review  #22 (line in Coconut source)
from prelude.Control.Lens import preview  #22 (line in Coconut source)
from prelude.Control.Lens import indices  #22 (line in Coconut source)
from prelude.Control.Lens import itraversed  #22 (line in Coconut source)
from prelude.Control.Lens import taking  #22 (line in Coconut source)
from prelude.Control.Lens import both  #22 (line in Coconut source)
from prelude.Control.Lens import ix  #22 (line in Coconut source)
from prelude.Control.Lens import has  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U7e  #23 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U2e_U2e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U40_U7e  #32 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #33 (line in Coconut source)
from prelude.Data.Aeson import String  #33 (line in Coconut source)
from prelude.Data.Aeson import Number  #33 (line in Coconut source)
from prelude.Data.Aeson import Null  #33 (line in Coconut source)
from prelude.Data.Aeson import Bool  #33 (line in Coconut source)
from prelude.Data.Aeson import Object  #33 (line in Coconut source)
import prelude.Data.Aeson.Lens as J  #34 (line in Coconut source)
from prelude.Data.Array import listArray  #35 (line in Coconut source)
from prelude.Data.Array.Lens import ixmapped  #36 (line in Coconut source)
from prelude.Data.Bits.Lens import bitAt  #37 (line in Coconut source)
from prelude.Data.Bits.Lens import byteAt  #37 (line in Coconut source)
from prelude.Data.Bits.Lens import bits  #37 (line in Coconut source)
from prelude.Data.Bits.Lens import bytewise  #37 (line in Coconut source)
from prelude.Data.Bits.Lens import _coconut_op_U2e_U7c_U2e_U7e  #37 (line in Coconut source)
from prelude.Data.Bits.Lens import _coconut_op_U2e_U26_U2e_U7e  #37 (line in Coconut source)
import prelude.Data.ByteString.Lens as B  #38 (line in Coconut source)
from prelude.Data.Complex.Lens import _realPart  #39 (line in Coconut source)
from prelude.Data.Complex.Lens import _imagPart  #39 (line in Coconut source)
from prelude.Data.Complex.Lens import _polar  #39 (line in Coconut source)
from prelude.Data.Complex.Lens import _magnitude  #39 (line in Coconut source)
from prelude.Data.Complex.Lens import _phase  #39 (line in Coconut source)
from prelude.Data.Complex.Lens import _conjugate  #39 (line in Coconut source)
from prelude.Data.Data.Lens import template  #40 (line in Coconut source)
from prelude.Data.Dynamic import toDyn  #41 (line in Coconut source)
from prelude.Data.Dynamic.Lens import _Dynamic  #42 (line in Coconut source)
from prelude.Data.List.Lens import stripSuffix  #43 (line in Coconut source)
from prelude.Data.Map.Lens import toMapOf  #44 (line in Coconut source)
from prelude.Data.Sequence import Seq  #45 (line in Coconut source)
from prelude.Data.Sequence.Lens import viewL  #46 (line in Coconut source)
from prelude.Data.Sequence.Lens import viewR  #46 (line in Coconut source)
from prelude.Data.Sequence.Lens import sliced as slicedSeq  #46 (line in Coconut source)
from prelude.Data.Sequence.Lens import slicedTo  #46 (line in Coconut source)
from prelude.Data.Sequence.Lens import slicedFrom  #46 (line in Coconut source)
from prelude.Data.Sequence.Lens import seqOf  #46 (line in Coconut source)
from prelude.Data.Set.Lens import setmapped  #47 (line in Coconut source)
from prelude.Data.Set.Lens import setOf  #47 (line in Coconut source)
from prelude.Data.Text.Lens import packed  #48 (line in Coconut source)
from prelude.Data.Text.Lens import unpacked  #48 (line in Coconut source)
from prelude.Data.Text.Lens import builder  #48 (line in Coconut source)
from prelude.Data.Text.Lens import text  #48 (line in Coconut source)
from prelude.Data.Tree import Node  #49 (line in Coconut source)
from prelude.Data.Tree.Lens import root  #50 (line in Coconut source)
from prelude.Data.Tree.Lens import branches  #50 (line in Coconut source)
from prelude.Data.Typeable.Lens import _cast  #51 (line in Coconut source)
from prelude.Data.Vector.Lens import vector  #52 (line in Coconut source)
from prelude.Data.Vector.Lens import sliced  #52 (line in Coconut source)
from prelude.Data.Vector.Lens import ordinals  #52 (line in Coconut source)
from prelude.Data.Vector.Lens import toVectorOf  #52 (line in Coconut source)
from prelude.Numeric.Lens import base  #53 (line in Coconut source)
from prelude.Numeric.Lens import hex_  #53 (line in Coconut source)
from prelude.Numeric.Lens import binary  #53 (line in Coconut source)
from prelude.Numeric.Lens import adding  #53 (line in Coconut source)
from prelude.Numeric.Lens import multiplying  #53 (line in Coconut source)
from prelude.Numeric.Lens import exponentiating  #53 (line in Coconut source)
from prelude.Numeric.Lens import negated  #53 (line in Coconut source)
from prelude.Numeric.Lens import integral  #53 (line in Coconut source)
from prelude.System.Exit.Lens import _ExitFailure  #54 (line in Coconut source)
from prelude.System.Exit.Lens import _ExitSuccess  #54 (line in Coconut source)
from prelude.System.FilePath.Lens import basename  #55 (line in Coconut source)
from prelude.System.FilePath.Lens import directory  #55 (line in Coconut source)
from prelude.System.FilePath.Lens import extension  #55 (line in Coconut source)
from prelude.System.FilePath.Lens import filename  #55 (line in Coconut source)
from prelude.System.FilePath.Lens import _coconut_op_U3c_U2f_U3e_U7e  #55 (line in Coconut source)
from prelude.System.FilePath.Lens import _coconut_op_U3c_U2e_U3e_U7e  #55 (line in Coconut source)
from prelude.System.IO.Error import mkIOError  #56 (line in Coconut source)
from prelude.System.IO.Error import doesNotExistErrorType  #56 (line in Coconut source)
from prelude.System.IO.Error import ioeGetErrorType  #56 (line in Coconut source)
import prelude.System.IO.Error.Lens as E  #57 (line in Coconut source)
from prelude.tests.helpers import raised  #58 (line in Coconut source)


def test_numeric() -> None:  #61 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("ff", hex_), (_coconut_op_U5e_U3f)("-FF", hex_), (_coconut_op_U5e_U3f)("fg", hex_), (_coconut_op_U5e_U3f)("0xff", hex_), (_coconut_op_U5e_U3f)("", hex_), (_coconut_op_U5e_U3f)(" 1", hex_)) == (  #62 (line in Coconut source)
        Just(255), Just(-255), nothing, nothing, nothing, nothing)  #63 (line in Coconut source)
    assert (review(hex_, 255), review(binary, -5), review(base(36), 35), review(hex_, 0)) == ("ff", "-101", "z", "0")  #65 (line in Coconut source)
    assert (isinstance)(raised(lambda: base(1)), ValueError)  #66 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(adding(2), 10))(5) == 68  #67 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(5, multiplying(4)), (_coconut_op_U5e_U2e)(5, negated), (_coconut_op_U5e_U2e)(3, exponentiating(2))) == (20, -5, 9)  #68 (line in Coconut source)
    assert (isinstance)(raised(lambda: multiplying(0)), ValueError)  #69 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(2.0, integral), (_coconut_op_U5e_U3f)(2.5, integral)) == (Just(2), nothing)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numeric)  #61 (line in Coconut source)


def test_bits() -> None:  #73 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(bitAt(3), True))(0), ((_coconut_op_U2e_U7e)(bitAt(0), False))(15), (_coconut_op_U5e_U2e)(8, bitAt(3))) == (8, 14, True)  #74 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(0x1234, byteAt(1)), ((_coconut_op_U2e_U7e)(byteAt(0), 0xFF))(0x1234)) == (0x12, 0x12FF)  #75 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(5, taking(4, bits)) == [True, False, True, False]  #76 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(-1, bits) == [True,]  #77 (line in Coconut source)
    assert [((_coconut_op_U25_U7e)(bits, (_coconut.operator.not_)))(n) for n in (5, 0, -1, 12)] == [~n for n in (5, 0, -1, 12)]  #78 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(indices(lambda i: i % 2 == 0), bits), False))(0b1111) == 0b1010  #79 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(bytewise, 1))(0x0102) == 0x0203  #80 (line in Coconut source)
    assert (((_coconut_op_U2e_U7c_U2e_U7e)(both, 1))((1, 6)), ((_coconut_op_U2e_U26_U2e_U7e)(both, 4))((1, 6))) == ((1, 7), (0, 4))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bits)  #73 (line in Coconut source)


def test_text() -> None:  #84 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)("ab", unpacked), (_coconut_op_U5e_U2e)(["a", "b"], packed), ((_coconut_op_U25_U7e)(unpacked, _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))("ab")) == (["a", "b"], "ab", "ba")  #85 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)("ab", _coconut_forward_compose(from_(builder), builder)) == "ab"  #86 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(text, (lambda i, c: c if i else "z")))("ab") == "zb"  #87 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(b"ab", B.unpackedBytes), (_coconut_op_U5e_U2e)([97,], B.packedBytes), (_coconut_op_U5e_U2e)("\xff", B.packedChars)) == ([97, 98], b"a", b"\xff")  #88 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(B.chars, str.upper))(b"ab"), ((_coconut_op_U2b_U7e)(B.bytes_, 1))(b"ab")) == (b"AB", b"bc")  #89 (line in Coconut source)
    assert (stripSuffix(".py", "a.py"), stripSuffix([1,], [2,])) == (Just("a"), nothing)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #84 (line in Coconut source)


def test_containers() -> None:  #93 (line in Coconut source)
    assert (toMapOf)(itraversed, [5, 6]) == {0: 5, 1: 6}  #94 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(setmapped, (lambda n: n // 2)))({1, 2, 3}), setOf(both, (1, 1))) == ({0, 1}, {1})  #95 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(ix(0), from_(viewL), viewL), 5))(Seq(1, 2)) == Seq(5, 2)  #96 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(Seq(), _coconut_forward_compose(from_(viewL), viewL)), (_coconut_op_U5e_U2e)(Seq(1, 2), _coconut_forward_compose(from_(viewR), viewR))) == (Seq(), Seq(1, 2))  #97 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(slicedSeq(1, 3), 0))(Seq(1, 2, 3, 4)) == Seq(1, 0, 0, 4)  #98 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e_U2e)(Seq(1, 2, 3), slicedTo(2)), (_coconut_op_U5e_U40_U2e_U2e)(Seq(1, 2, 3), slicedFrom(2))) == ([1, 2], [(2, 3),])  #99 (line in Coconut source)
    assert seqOf(both, (1, 2)) == Seq(1, 2)  #100 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(branches, []))(((_coconut_op_U2e_U7e)(root, 5))(Node(1, [Node(2),]))) == Node(5)  #101 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)([1, 2], vector), toVectorOf(both, (1, 2))) == ((1, 2), (1, 2))  #102 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(sliced(1, 2), _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))((1, 2, 3, 4)) == (1, 3, 2, 4)  #103 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(ordinals([0, 3]), 10))((1, 2, 3, 4)) == (10, 2, 3, 40)  #104 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(ixmapped((1, 3)), 0))(listArray((0, 2), "abc")) == listArray((1, 3), "aaa")  #105 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(ixmapped((1, 3)), (lambda i: i - 1)))(listArray((0, 2), "abc")) == listArray((1, 3), "abc")  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #93 (line in Coconut source)


def test_complex() -> None:  #109 (line in Coconut source)
    z = 3 + 4j  #110 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(z, _realPart), ((_coconut_op_U2e_U7e)(_imagPart, 0))(z), (_coconut_op_U5e_U2e)(z, _magnitude), (_coconut_op_U5e_U2e)(z, _conjugate)) == (3, 3 + 0j, 5, 3 - 4j)  #111 (line in Coconut source)
    assert cmath.isclose(((_coconut_op_U2e_U7e)(_magnitude, 10))(z), 6 + 8j) and cmath.isclose(((_coconut_op_U2e_U7e)(_phase, 0))(z), 5 + 0j)  #112 (line in Coconut source)
    assert cmath.isclose((_coconut_op_U5e_U2e)((2, 0), from_(_polar)), 2 + 0j)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_complex)  #109 (line in Coconut source)


def test_dynamic() -> None:  #116 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(toDyn(5), _Dynamic(int)), (_coconut_op_U5e_U3f)(toDyn(5), _Dynamic(str))) == (Just(5), nothing)  #117 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, "a", 2], _coconut_forward_compose(_cast(int), itraversed)) == [1, 2]  #118 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([("a", 1), ("b", [2, 3])], template(int)) == [1, 2, 3]  #119 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(template(int), 2))([("a", 1), ("b", [2, 3])]) == [("a", 2), ("b", [4, 6])]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #116 (line in Coconut source)


def test_filepath() -> None:  #123 (line in Coconut source)
    p = "src/lib/main.tar.gz"  #124 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(p, basename), (_coconut_op_U5e_U2e)(p, extension), (_coconut_op_U5e_U2e)(p, filename), (_coconut_op_U5e_U2e)(p, directory)) == (  #125 (line in Coconut source)
        "main.tar", ".gz", "main.tar.gz", "src/lib")  #126 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(extension, ".py"))(p) == "src/lib/main.tar.py"  #128 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(basename, "x"))(p), ((_coconut_op_U2e_U7e)(filename, "x"))(p), ((_coconut_op_U2e_U7e)(directory, "y"))(p)) == (  #129 (line in Coconut source)
        "src/lib/x.gz", "src/lib/x", "y/main.tar.gz")  #130 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(basename, str.upper))("main.py"), ((_coconut_op_U2e_U7e)(filename, "x"))("main.py")) == ("MAIN.py", "x")  #132 (line in Coconut source)
    assert (((_coconut_op_U3c_U2f_U3e_U7e)(both, "c"))(("a", "b")), ((_coconut_op_U3c_U2e_U3e_U7e)(both, "py"))(("a", "b"))) == (("a/c", "b/c"), ("a.py", "b.py"))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filepath)  #123 (line in Coconut source)


def test_exit() -> None:  #136 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(SystemExit(3), _ExitFailure), (_coconut_op_U5e_U3f)(SystemExit(0), _ExitFailure), (_coconut_op_U5e_U3f)(SystemExit("no"), _ExitFailure)) == (  #137 (line in Coconut source)
        Just(3), nothing, Just(1))  #138 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(SystemExit(), _ExitSuccess), (_coconut_op_U5e_U3f)(SystemExit(3), _ExitSuccess), (_coconut_op_U5e_U3f)(ValueError(), _ExitSuccess)) == (  #140 (line in Coconut source)
        Just(()), nothing, nothing)  #141 (line in Coconut source)
    assert review(_ExitFailure, 2).code == 2  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exit)  #136 (line in Coconut source)


def test_ioerror() -> None:  #146 (line in Coconut source)
    err = mkIOError(doesNotExistErrorType, "load", nothing, Just("app.cfg"))  #147 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(err, E.location), (_coconut_op_U5e_U2e)(err, E.fileName), (_coconut_op_U5e_U2e)(err, E.handle)) == ("load", Just("app.cfg"), nothing)  #148 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(err, _coconut_forward_compose(E._NoSuchThing, E.errorType)), (_coconut_op_U5e_U3f)(err, _coconut_forward_compose(E._EOF, E.errorType))) == (Just(()), nothing)  #149 (line in Coconut source)
    moved = (((_coconut_op_U2e_U7e)(  #150 (line in Coconut source)
        E.description, "gone"))(((_coconut_op_U2e_U7e)(  #154 (line in Coconut source)
        E.fileName, Just("b")))(((_coconut_op_U2e_U7e)(  #153 (line in Coconut source)
        E.location, "save"))(err))))  #152 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(moved, E.location), (_coconut_op_U5e_U2e)(moved, E.fileName), (_coconut_op_U5e_U2e)(moved, E.description)) == ("save", Just("b"), "gone")  #156 (line in Coconut source)
    assert ((isinstance)(moved, FileNotFoundError), (_coconut_op_U5e_U2e)(err, E.location)) == (True, "load")  #157 (line in Coconut source)
    denied = ((_coconut_op_U3f_U7e)(E.errno, 13))(err)  #158 (line in Coconut source)
    assert ((isinstance)(denied, PermissionError), (_coconut_op_U5e_U2e)(denied, E.location)) == (True, "load")  #159 (line in Coconut source)
    assert ioeGetErrorType(denied) == ioeGetErrorType(PermissionError())  #160 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(review(E._EOF, ()), E._EOF)) == Just(())  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ioerror)  #146 (line in Coconut source)


def test_exceptions() -> None:  #164 (line in Coconut source)
    divide = evaluate(lambda: 1 // 0)  #165 (line in Coconut source)
    assert unIO(catching(_DivideByZero, divide, lambda _: pure("caught"))) == "caught"  #166 (line in Coconut source)
    assert unIO(catching_(_ArithException, divide, pure("caught"))) == "caught"  #167 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(catching(_ErrorCall, divide, pure))), DivideByZero)  #168 (line in Coconut source)
    assert unIO(handling(_ErrorCall, lambda msg: pure(msg + "!"), IO(lambda: error("oops")))) == "oops!"  #169 (line in Coconut source)
    assert unIO(trying(_ErrorCall, IO(lambda: error("oops")))) == Left("oops")  #170 (line in Coconut source)
    assert unIO(trying(_ErrorCall, IO(lambda: 5))) == Right(5)  #171 (line in Coconut source)
    assert (unIO(trying_(_DivideByZero, divide)), unIO(trying_(_DivideByZero, IO(lambda: 5)))) == (nothing, Just(5))  #172 (line in Coconut source)
    assert unIO(trying(_AssertionFailed, throwingM(_AssertionFailed, "bad"))) == Left("bad")  #173 (line in Coconut source)
    missing = throwIO(mkIOError(doesNotExistErrorType, "load", nothing, Just("x")))  #174 (line in Coconut source)
    assert unIO(trying(_coconut_forward_compose(E.fileName, _IOException), missing)) == Left(Just("x"))  #175 (line in Coconut source)
    assert unIO(trying(_coconut_forward_compose(E._NoSuchThing, E.errorType, exception(OSError)), missing)) == Left(())  #176 (line in Coconut source)
    assert (has)(_ErrorCall, ErrorCall("x"))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions)  #164 (line in Coconut source)


_DOC: T.Any = {"users": [{"name": "Ann", "age": 30}, {"name": "Bo"}], "ok": True, "none": None, "pi": 3.5}  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


def test_json() -> None:  #183 (line in Coconut source)
    v = toJSON(_DOC)  #184 (line in Coconut source)
    names = _coconut_forward_compose(J.key("name"), J.values, J.key("users"))  #185 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(v, _coconut_forward_compose(J._String, names)) == ["Ann", "Bo"]  #186 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)((((_coconut_op_U25_U7e)(_coconut_forward_compose(J._String, names), str.upper))(v)), names) == [String("ANN"), String("BO")]  #187 (line in Coconut source)
    older = ((_coconut_op_U2b_U7e)(_coconut_forward_compose(J._Number, J.key("age"), J.nth(0), J.key("users")), 1))(v)  #188 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(older, _coconut_forward_compose(J.key("age"), J.nth(0), J.key("users"))) == Just(Number(31))  #189 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._Bool, J.key("ok"))), (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._Null, J.key("none"))), (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J.nonNull, J.key("none")))) == (  #190 (line in Coconut source)
        Just(True), Just(()), nothing)  #191 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._Integer, J.key("pi"))), (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._Double, J.key("pi"))), (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._String, J.key("pi")))) == (  #193 (line in Coconut source)
        Just(3), Just(3.5), nothing)  #194 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(v, J.key("missing")), (_coconut_op_U5e_U3f)(v, J.nth(0)), (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J.nth(9), J.key("users")))) == (nothing, nothing, nothing)  #196 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(v, _coconut_forward_compose(J.members, J.nth(0), J.key("users"))) == [("name", String("Ann")), ("age", Number(30))]  #197 (line in Coconut source)
    assert review(J._String, "a") == String("a")  #198 (line in Coconut source)
    assert review(_coconut_forward_compose(J._Bool, J.nonNull), True) == Bool(True)  #199 (line in Coconut source)
    assert (review(J._Null, ()), review(J._Object, {})) == (Null(), Object({}))  #200 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._JSON(int), J.key("age"), J.nth(0), J.key("users"))) == Just(30)  #201 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(v, _coconut_forward_compose(J._JSON(int), J.key("users"))) == nothing  #202 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(b"key", J._Key) == "key"  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #183 (line in Coconut source)


def test_json_text() -> None:  #206 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(J.nth(0), J.key("a")), 5))('{"a": [1, 2]}') == '{"a":[5,2]}'  #207 (line in Coconut source)
    assert ((_coconut_op_U3f_U7e)(J.atKey("b"), [True,]))(b'{"a": 1}') == b'{"a":1,"b":[true]}'  #208 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(J.atKey("a"), nothing))('{"a": 1, "b": 2}') == '{"b":2}'  #209 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(_coconut_forward_compose(J._Number, J.values), 2))("[1, 2]") == "[2,4]"  #210 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("oops", J._Value), ((_coconut_op_U2e_U7e)(J.values, 1))("oops")) == (nothing, "oops")  #211 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(J._String, str.upper))('"a"') == '"A"'  #212 (line in Coconut source)
    assert preview(J._JSON(T.List[int]), "[1, 2]") == Just([1, 2])  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_text)  #206 (line in Coconut source)
