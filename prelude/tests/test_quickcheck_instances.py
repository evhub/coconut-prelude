#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaae63cd8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_quickcheck_instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.QuickCheck.Instances."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Data.Aeson as A  #8 (line in Coconut source)
import prelude.Data.Binary as Binary  #9 (line in Coconut source)
import prelude.Data.Bimap as Bimap  #10 (line in Coconut source)
import prelude.Data.Heap as Heap  #11 (line in Coconut source)
import prelude.Data.MultiSet as MultiSet  #12 (line in Coconut source)
import prelude.Data.OrdPSQ as OrdPSQ  #13 (line in Coconut source)
import prelude.Data.Serialize as Serialize  #14 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Right  #15 (line in Coconut source)
from prelude import show  #15 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.Data.Array import Array  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.DList import DList  #19 (line in Coconut source)
from prelude.Data.Fixed import Centi  #20 (line in Coconut source)
from prelude.Data.Int import Int64  #21 (line in Coconut source)
from prelude.Data.Sequence import Seq  #22 (line in Coconut source)
from prelude.Data.Time import Day  #23 (line in Coconut source)
from prelude.Data.Time import DiffTime  #23 (line in Coconut source)
from prelude.Data.Time import LocalTime  #23 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #23 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #23 (line in Coconut source)
from prelude.Data.Time import TimeZone  #23 (line in Coconut source)
from prelude.Data.Time import UTCTime  #23 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #23 (line in Coconut source)
from prelude.Data.UUID import UUID  #33 (line in Coconut source)
from prelude.Data.Version import Version  #34 (line in Coconut source)
from prelude.Data.Word import Word8  #35 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #36 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #37 (line in Coconut source)
from prelude.Test.QuickCheck import generate  #37 (line in Coconut source)
from prelude.Test.QuickCheck import resize  #37 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #37 (line in Coconut source)


def samples(tp: T.Any) -> T.List[T.Any]:  #40 (line in Coconut source)
    return [unIO(generate(resize(i, arbitrary(tp)))) for i in range(30)]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #40 (line in Coconut source)


simple = [  #45 (line in Coconut source)
    Word8,  #46 (line in Coconut source)
    Int64,  #47 (line in Coconut source)
    Natural,  #48 (line in Coconut source)
    Centi,  #49 (line in Coconut source)
    Fraction,  #50 (line in Coconut source)
    complex,  #51 (line in Coconut source)
    bytes,  #52 (line in Coconut source)
    Day,  #53 (line in Coconut source)
    DiffTime,  #54 (line in Coconut source)
    NominalDiffTime,  #55 (line in Coconut source)
    UTCTime,  #56 (line in Coconut source)
    TimeOfDay,  #57 (line in Coconut source)
    TimeZone,  #58 (line in Coconut source)
    LocalTime, UUID, Version]  #59 (line in Coconut source)
applied = [  #61 (line in Coconut source)
    CI[str],  #62 (line in Coconut source)
    Seq[str],  #63 (line in Coconut source)
    DList[int],  #64 (line in Coconut source)
    MultiSet.MultiSet[int],  #65 (line in Coconut source)
    Heap.Heap[int],  #66 (line in Coconut source)
    Bimap.Bimap[int, str],  #67 (line in Coconut source)
    OrdPSQ.OrdPSQ[int, int, str], Array[str]]  #68 (line in Coconut source)


@pytest.mark.parametrize("tp", simple + applied)  #72 (line in Coconut source)
def test_types(tp):  #73 (line in Coconut source)
    xs = samples(tp)  #74 (line in Coconut source)
    wanted = T.get_origin(tp) or tp  #75 (line in Coconut source)
    assert all(((isinstance)(x, wanted) for x in xs))  #76 (line in Coconut source)
    # shrinking gives values of the same type, and ends
    smaller = (  #78 (line in Coconut source)
        (list)(  #81 (line in Coconut source)
        (takewhile)(lambda x: x is not None,  #80 (line in Coconut source)
        iterate(lambda x: next(iter(shrink(tp, x)), None), xs[-1]))))  #79 (line in Coconut source)
    assert len(smaller) < 200 and all(((isinstance)(x, wanted) for x in smaller))  #83 (line in Coconut source)



@pytest.mark.parametrize(  #86 (line in Coconut source)
    "tp", [  #87 (line in Coconut source)
        A.Value,  #89 (line in Coconut source)
        Word8,  #90 (line in Coconut source)
        Centi,  #91 (line in Coconut source)
        Fraction,  #92 (line in Coconut source)
        UTCTime,  #93 (line in Coconut source)
        TimeOfDay,  #94 (line in Coconut source)
        LocalTime,  #95 (line in Coconut source)
        ZonedTime,  #96 (line in Coconut source)
        UUID,  #97 (line in Coconut source)
        Version,  #98 (line in Coconut source)
        Day,  #99 (line in Coconut source)
        Seq[str]])  #100 (line in Coconut source)
def test_json_round_trip(tp):  #103 (line in Coconut source)
    xs = samples(tp)  #104 (line in Coconut source)
    assert [A.eitherDecode(tp, A.encode(x)) for x in xs] == [Right(x) for x in xs]  #105 (line in Coconut source)



@pytest.mark.parametrize(  #108 (line in Coconut source)
    "tp", [Word8, Int64, Natural, Centi, Fraction, bytes, Day, UTCTime, UUID, Seq[str]])  #109 (line in Coconut source)
def test_binary_round_trip(tp):  #111 (line in Coconut source)
    xs = samples(tp)  #112 (line in Coconut source)
    assert [Binary.decode(tp, Binary.encode(x)) for x in xs] == xs  #113 (line in Coconut source)
    assert [Serialize.decode(tp, Serialize.encode(x)) for x in xs] == [  #114 (line in Coconut source)
        Right(x) for x in xs]  #115 (line in Coconut source)



def test_binary_format():  #119 (line in Coconut source)
    assert Binary.encode(Natural(258)) == b"\0" * 7 + b"\x01\x02"  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        Binary.encode(Natural(2**64))  #122 (line in Coconut source)
        == b"\x01" + b"\0" * 7 + b"\x09" + b"\0" * 8 + b"\x01")  #123 (line in Coconut source)
    assert Binary.encode(Centi(1.5)) == Binary.encode(150)  #125 (line in Coconut source)



def test_show_values():  #128 (line in Coconut source)
    assert show(A.toJSON([1, None])) == "Array [Number 1,Null]"  #129 (line in Coconut source)
    assert show(Just(Int64(-6))) == "Just (-6)" and show(Just(Int64(6))) == "Just 6"  #130 (line in Coconut source)



def test_invariants():  #133 (line in Coconut source)
    assert all((x == mk(x.original) for x in samples(CI[str])))  #134 (line in Coconut source)
    assert all((0 <= t.utctDayTime.seconds() < 86400 for t in samples(UTCTime)))  #135 (line in Coconut source)
    assert all((v.versionBranch for v in samples(Version)))  #136 (line in Coconut source)
    assert (list)(shrink(CI[str], mk("b"))) == [mk(""), mk("a")]  #137 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(shrink(bytes, b"\x02"), _coconut.slice(None, 2))) == [b"", b"\x00"]  #138 (line in Coconut source)
