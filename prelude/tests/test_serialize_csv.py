#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd5054f6a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_serialize_csv.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for cereal's Data.Serialize and cassava's Data.Csv.Incremental."""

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

from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import alt  #8 (line in Coconut source)
from prelude import bind  #8 (line in Coconut source)
from prelude import mconcat  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.Data.Array import listArray  #9 (line in Coconut source)
from prelude.Data.Int import Int  #10 (line in Coconut source)
from prelude.Data.Sequence import Seq  #11 (line in Coconut source)
from prelude.Data.Tree import Node  #12 (line in Coconut source)
from prelude.Data.Word import Word8  #13 (line in Coconut source)
from prelude.Data.Word import Word16  #13 (line in Coconut source)
import prelude.Data.Binary as Bin  #14 (line in Coconut source)
import prelude.Data.Csv as Csv  #15 (line in Coconut source)
import prelude.Data.Csv.Incremental as I  #16 (line in Coconut source)
import prelude.Data.Serialize as S  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def size(n: int) -> bytes:  #20 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)(8, "big")  #20 (line in Coconut source)


# cereal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #20 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #26 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('radius',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        radius: float  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #27 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.NamedTuple("Square", [("side", 'Word8')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('side',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        side: Word8  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #28 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    Shape = Circle | Square  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square)  #26 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #26 (line in Coconut source)
    Shape = _coconut_union_Shape  #26 (line in Coconut source)

class Celsius():  #31 (line in Coconut source)
    """A type with its own format."""  #32 (line in Coconut source)

    def __init__(self, degrees: int) -> None:  #34 (line in Coconut source)
        self.degrees = degrees  # NOQA (initialization)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __putSerialize__(self) -> S.Put:  #37 (line in Coconut source)
        return _coconut_tail_call_of(S.putWord8)(self.degrees + 100)  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __getSerialize__() -> S.Get[T.Any]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(S.getWord8.__fmap__)(lambda n: Celsius(n - 100))  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    Several = _coconut.TypeAliasType("Several", '(_coconut.typing.Tuple[int, str, bool, Fraction])')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    Several = _coconut_type_alias('Several', '(_coconut.typing.Tuple[int, str, bool, Fraction])', _coconut.globals())  #43 (line in Coconut source)



def test_cereal_format() -> None:  #46 (line in Coconut source)
    assert S.encode(1.5) == bytes.fromhex("3ff8000000000000")  #47 (line in Coconut source)
    assert S.encode(Circle(1.5)) == b"\0" + S.encode(1.5)  #48 (line in Coconut source)
    assert S.encode([Just(1.5), nothing]) == size(2) + b"\x01" + S.encode(1.5) + b"\0"  #49 (line in Coconut source)
    # all but floats look like binary's
    assert S.encode([1, 2**70, -(2**70)]) == Bin.encode([1, 2**70, -(2**70)])  #51 (line in Coconut source)
    assert S.encode(1.5) != Bin.encode(1.5) and Bin.decode(float, Bin.encode(1.5)) == 1.5  #52 (line in Coconut source)
    assert S.encode([Celsius(20),]) == size(1) + b"\x78"  #53 (line in Coconut source)
    assert S.encode(300, Word16) == b"\x01\x2c"  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_format)  #46 (line in Coconut source)


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[float]]  #57 (line in Coconut source)
@pytest.mark.parametrize("tp, x", [  #57 (line in Coconut source)
    (float, -0.1),  #58 (line in Coconut source)
    (float, float("inf")),  #59 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Sequence[Maybe[float]]', _coconut_type_expr_0], [Just(1.5), nothing]),  #60 (line in Coconut source)
    (Several, (2**100, "h\xe9", True, Fraction(1, 3))),  #61 (line in Coconut source)
    (T.Mapping[str, float], {"a": 1.0, "b": 2.5}),  #62 (line in Coconut source)
    (Shape, Circle(2.0)),  #63 (line in Coconut source)
    (Int, 7)])  #64 (line in Coconut source)
def test_cereal_round_trips(tp: T.Any, x: T.Any) -> None:  #66 (line in Coconut source)
    assert S.decode(tp, S.encode(x, tp)) == Right(x)  #67 (line in Coconut source)
    assert S.runGetState(S.get(tp), b"!" + S.encode(x, tp) + b"rest", 1) == Right(  #68 (line in Coconut source)
        (x, b"rest"))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_round_trips)  #57 (line in Coconut source)


def test_cereal_errors() -> None:  #73 (line in Coconut source)
    # what cereal says
    assert S.decode(int, b"") == Left("too few bytes\nFrom:\tdemandInput\n\n")  #75 (line in Coconut source)
    assert S.runGet(S.label("a", S.label("b", S.getWord8)), b"") == Left(  #76 (line in Coconut source)
        "too few bytes\nFrom:\tdemandInput\n\tb\n\ta\n\n")  #77 (line in Coconut source)
    assert S.runGet(S.Get.__fail__("oh"), b"") == Left(  #79 (line in Coconut source)
        "Failed reading: oh\nEmpty call stack\n")  #80 (line in Coconut source)
    assert T.cast(T.Any, S.decode(T.List[Celsius], size(1) + b"\x78")).x[0].degrees == 20  #82 (line in Coconut source)
    assert S.runGet(S.expect(5), S.encode(5)) == Right(5)  #83 (line in Coconut source)
    assert S.runGet((alt)(S.expect(5), S.expect(6)), S.encode(6)) == Right(6)  #84 (line in Coconut source)
    assert (isinstance)(S.runGet(S.expect(5), S.encode(6)), Left)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_errors)  #73 (line in Coconut source)


def test_cereal_partial() -> None:  #88 (line in Coconut source)
    first = T.cast(T.Any, S.runGetPartial(S.get(T.List[float]), b""))  #89 (line in Coconut source)
    data_ = S.encode([1.0, 2.0]) + b"rest"  #90 (line in Coconut source)
    pieces = [data_[i:i + 3] for i in range(0, len(data_), 3)]  #91 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def fed(result: T.Any, piece: bytes) -> T.Any:  #93 (line in Coconut source)
        if (isinstance)(result, S.Partial):  #96 (line in Coconut source)
            return _coconut_tail_call_of(result.resume)(piece)  #95 (line in Coconut source)
        return _coconut_tail_call_of(S.Done)(result.value, result.rest + piece)  #97 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fed, None, lambda: {"T": lambda: T, "bytes": lambda: bytes})  #93 (line in Coconut source)


    assert reduce(fed, pieces, first) == S.Done([1.0, 2.0], b"rest")  #100 (line in Coconut source)
    assert reduce(fed, pieces, first.__fmap__(sum)) == S.Done(3.0, b"rest")  #101 (line in Coconut source)
    assert first.resume(b"") == S.Fail("too few bytes\nFrom:\tdemandInput\n\n", b"")  #102 (line in Coconut source)
    assert S.runGetLazyState(S.getWord16be, [b"\x01", b"\x02", b"\x03"]) == Right(  #103 (line in Coconut source)
        (258, b"\x03"))  #104 (line in Coconut source)
    assert (  #106 (line in Coconut source)
        S.runGet(  #107 (line in Coconut source)
            (bind)(S.ensure(2), (lambda bs: S.uncheckedSkip(9).__fmap__(const(bs)))), b"abc")  #108 (line in Coconut source)
        == Right(b"abc"))  #110 (line in Coconut source)
    assert (isinstance)(S.runGet(S.ensure(4), b"abc"), Left)  #112 (line in Coconut source)
    assert S.runGet((bind)(S.uncheckedLookAhead(2), (lambda bs: S.getBytes(3).__fmap__(lambda more: (bs, more)))), b"abc") == Right(  #113 (line in Coconut source)
        (b"ab", b"abc"))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_partial)  #88 (line in Coconut source)


@pytest.mark.parametrize("putter, getter, x", [(  #118 (line in Coconut source)
        S.putTwoOf(S.putWord8, S.putFloat32le),  #120 (line in Coconut source)
        S.getTwoOf(S.getWord8, S.getFloat32le),  #121 (line in Coconut source)
        (1, 0.5)),  #122 (line in Coconut source)
    (S.putListOf(S.putWord16be), S.getListOf(S.getWord16be), [1, 2, 3]),  #124 (line in Coconut source)
    (S.putSeqOf(S.putWord8), S.getSeqOf(S.getWord8), Seq(1, 2)), (  #125 (line in Coconut source)
        S.putIArrayOf(S.putWord8, S.putInt8),  #127 (line in Coconut source)
        S.getIArrayOf(S.getWord8, S.getInt8),  #128 (line in Coconut source)
        listArray((1, 3), [-1, 0, 1])), (  #129 (line in Coconut source)
        S.putTreeOf(S.putWord8),  #132 (line in Coconut source)
        S.getTreeOf(S.getWord8),  #133 (line in Coconut source)
        Node(1, [Node(2, []), Node(3, [Node(4, []),])])), (  #134 (line in Coconut source)
        S.putMapOf(S.putWord8, S.putWord8),  #137 (line in Coconut source)
        S.getMapOf(S.getWord8, S.getWord8),  #138 (line in Coconut source)
        {2: 3, 1: 4}),  #139 (line in Coconut source)
    (S.putSetOf(S.putWord8), S.getSetOf(S.getWord8), frozenset((3, 1))),  #141 (line in Coconut source)
    (S.putMaybeOf(S.putWord8), S.getMaybeOf(S.getWord8), Just(1)),  #142 (line in Coconut source)
    (S.putMaybeOf(S.putWord8), S.getMaybeOf(S.getWord8), nothing), (  #143 (line in Coconut source)
        S.putEitherOf(S.putWord8, S.putInt8),  #145 (line in Coconut source)
        S.getEitherOf(S.getWord8, S.getInt8),  #146 (line in Coconut source)
        Left(1)), (  #147 (line in Coconut source)
        S.putEitherOf(S.putWord8, S.putInt8),  #150 (line in Coconut source)
        S.getEitherOf(S.getWord8, S.getInt8),  #151 (line in Coconut source)
        Right(-1))])  #152 (line in Coconut source)
def test_cereal_containers(putter: T.Any, getter: T.Any, x: T.Any) -> None:  #155 (line in Coconut source)
    assert S.runGet(getter, S.runPut(putter(x))) == Right(x)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_containers)  #118 (line in Coconut source)


def test_cereal_nested() -> None:  #159 (line in Coconut source)
    nested = S.putNested(S.putWord8, S.putWord16be(258))  #160 (line in Coconut source)
    assert S.runPut(nested) == b"\x02\x01\x02"  #161 (line in Coconut source)
    assert S.runGet(S.getNested(S.getWord8, S.getWord16be), b"\x02\x01\x02") == Right(  #162 (line in Coconut source)
        258)  #163 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        (isinstance)(S.runGet(S.getNested(S.getWord8, S.getWord8), b"\x02\x01\x02"), Left))  #166 (line in Coconut source)
    assert (  #168 (line in Coconut source)
        S.runPut(S.putMapOf(S.putWord8, S.putWord8)({2: 3, 1: 4}))  #169 (line in Coconut source)
        == size(2) + b"\x01\x04\x02\x03")  #170 (line in Coconut source)
    assert S.runPutMBuilder(S.putWord8(1).__fmap__(const("x")))[1].build() == b"\x01"  #172 (line in Coconut source)
    many = [*range(20000),]  #173 (line in Coconut source)
    assert (  #174 (line in Coconut source)
        S.runGet(S.getListOf(S.getWord16be), S.runPut(S.putListOf(S.putWord16be)(many)))  #175 (line in Coconut source)
        == Right(many))  #176 (line in Coconut source)


# cassava:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cereal_nested)  #159 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('name', 'age')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        name: str  #183 (line in Coconut source)
        age: int  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #183 (line in Coconut source)

if TYPE_CHECKING:  #185 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    Row = _coconut_type_alias('Row', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #185 (line in Coconut source)



def fed(parser: T.Any, pieces: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #188 (line in Coconut source)
    """All of the records that a Parser gives, and what it ends as."""  #189 (line in Coconut source)
    return reduce(_fed_one, pieces, (parser.records, parser))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fed)  #188 (line in Coconut source)


def _fed_one(sofar: (_coconut.typing.Tuple[T.List[T.Any], T.Any]), piece: T.Any) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #193 (line in Coconut source)
    _coconut_where_after_0 = sofar[1].feed(piece)  #195 (line in Coconut source)


    return (sofar[0] + getattr(_coconut_where_after_0, "records", []), _coconut_where_after_0)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fed_one)  #193 (line in Coconut source)


def split(n: int, xs: T.Any) -> T.List[T.Any]:  #198 (line in Coconut source)
    return ([xs[i:i + n] for i in range(0, len(xs), n)] + [xs[:0],])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #198 (line in Coconut source)


TEXT = 'name,age\r\n"Ada ""L"", x",36\r\n\r\n"two\r\nlines",41\nZo\xeb,5\rlast,6'  #203 (line in Coconut source)
PEOPLE = [("Ada \"L\", x", 36), ("two\r\nlines", 41), ("Zo\xeb", 5), ("last", 6)]  #204 (line in Coconut source)


@pytest.mark.parametrize("n", [1, 2, 3, 5, 7, 11, 1000])  #207 (line in Coconut source)
@pytest.mark.parametrize("text", [TEXT, TEXT.encode(), TEXT + "\n"])  #208 (line in Coconut source)
def test_csv_incremental(n: int, text: T.Any) -> None:  #209 (line in Coconut source)
    # wherever the input is split
    recs, end = fed(I.decode(Row, I.HasHeader()), split(n, text))  #211 (line in Coconut source)
    assert recs == [Right(row) for row in PEOPLE] and (isinstance)(end, I.Done)  #212 (line in Coconut source)
    with_header = fed(I.decode(T.List[str], I.NoHeader()), split(n, text))[0]  #213 (line in Coconut source)
    assert with_header[0] == Right(["name", "age"]) and len(with_header) == 5  #214 (line in Coconut source)
    assert Csv.decode(Row, I.HasHeader(), text) == Right(PEOPLE)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv_incremental)  #207 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def after_header(parser: T.Any, pieces: T.List[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #218 (line in Coconut source)
    while True:  #218 (line in Coconut source)
        if not (isinstance)(parser, I.PartialH):  #221 (line in Coconut source)
            return (parser, pieces)  #220 (line in Coconut source)
        try:  #222 (line in Coconut source)
            _coconut_tre_check_0 = after_header is _coconut_recursive_func_0  #222 (line in Coconut source)
        except _coconut.NameError:  #222 (line in Coconut source)
            _coconut_tre_check_0 = False  #222 (line in Coconut source)
        if _coconut_tre_check_0:  #222 (line in Coconut source)
            (parser, pieces,) = (parser.feed(pieces[0]), pieces[1:],)  #222 (line in Coconut source)
            continue  #222 (line in Coconut source)
        else:  #222 (line in Coconut source)
            return _coconut_tail_call_of(after_header)(parser.feed(pieces[0]), pieces[1:])  #222 (line in Coconut source)
        return None  #218 (line in Coconut source)


_coconut_recursive_func_0 = after_header  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(after_header)  #218 (line in Coconut source)


@pytest.mark.parametrize("n", [1, 4, 1000])  #226 (line in Coconut source)
def test_csv_incremental_by_name(n: int) -> None:  #227 (line in Coconut source)
    done, rest = after_header(I.decodeByName(Person), split(n, TEXT))  #228 (line in Coconut source)
    assert (isinstance)(done, I.DoneH) and done.header == ["name", "age"]  #229 (line in Coconut source)
    assert fed(done.value, rest)[0] == [Right(Person(*row)) for row in PEOPLE]  #230 (line in Coconut source)
    ages = T.cast(T.Any, done.__fmap__(_coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age"))))).value  #231 (line in Coconut source)
    assert fed(ages, rest)[0] == [Right(age) for _, age in PEOPLE]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv_incremental_by_name)  #226 (line in Coconut source)


def test_csv_incremental_gives_records_early() -> None:  #235 (line in Coconut source)
    parser = T.cast(T.Any, I.decode(Row, I.NoHeader()))  #236 (line in Coconut source)
    one = parser.feed("a,1\nb")  #237 (line in Coconut source)
    two = one.feed(",x\r")  #238 (line in Coconut source)
    three = two.feed("\nc,3\n")  #239 (line in Coconut source)
    assert (one.records, two.records) == ([Right(("a", 1)),], [])  #240 (line in Coconut source)
    # a record that can't be converted doesn't stop the ones after it
    assert three.records == [Left('field 2: expected Int, got "x"'), Right(("c", 3))]  #242 (line in Coconut source)
    assert three.feed("") == I.Done([])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv_incremental_gives_records_early)  #235 (line in Coconut source)


def test_csv_incremental_errors() -> None:  #246 (line in Coconut source)
    bad = fed(I.decode(Row, I.NoHeader()), ['a,1\n"b', ",2\n", ""])  #247 (line in Coconut source)
    assert (  #248 (line in Coconut source)
        bad[0] == [Right(("a", 1)),] and  #249 (line in Coconut source)
        (isinstance)(bad[1], I.Fail)  #250 (line in Coconut source)
        and bad[1].msg.startswith("parse error"))  #251 (line in Coconut source)
    header_ = T.cast(T.Any, I.decodeHeader())  #253 (line in Coconut source)
    assert header_.feed("a;b\nrest") == I.DoneH(["a;b",], b"rest")  #254 (line in Coconut source)
    semicolons = T.cast(T.Any, I.decodeHeaderWith(Csv.DecodeOptions(";")))  #255 (line in Coconut source)
    assert (isinstance)(semicolons.feed("a;").feed("b"), I.PartialH)  #256 (line in Coconut source)
    assert semicolons.feed("a;").feed("b").feed("") == I.DoneH(["a", "b"], b"")  #257 (line in Coconut source)
    assert header_.feed("") == I.FailH(b"", "parse error: there is no header")  #258 (line in Coconut source)
    assert (isinstance)(T.cast(T.Any, I.decode(Row, I.HasHeader())).feed(""), I.Fail)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv_incremental_errors)  #246 (line in Coconut source)


def test_csv_incremental_encoding() -> None:  #262 (line in Coconut source)
    rows = [("a", 1), ("b,", 2)]  #263 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        I.encode(mconcat(map(I.encodeRecord, rows)))  #265 (line in Coconut source)
        == Csv.encode(rows)  #266 (line in Coconut source)
        == b'a,1\r\n"b,",2\r\n')  #267 (line in Coconut source)
    people = [Person("a", 1), Person("b", 2)]  #269 (line in Coconut source)
    named = (_coconut_op_U3c_U3e)(I.encodeNamedRecord(people[0]), I.encodeNamedRecord(people[1]))  #270 (line in Coconut source)
    assert I.encodeByName(["age", "name"], named) == b"age,name\r\n1,a\r\n2,b\r\n"  #271 (line in Coconut source)
    assert I.encodeDefaultOrderedByName(named) == b"name,age\r\na,1\r\nb,2\r\n"  #272 (line in Coconut source)
    assert named == I.NamedBuilder(tuple(people)) and hash(named) == hash(  #273 (line in Coconut source)
        I.NamedBuilder(tuple(people)))  #274 (line in Coconut source)
    many = reduce(lambda b, i: (_coconut_op_U3c_U3e)(b, I.encodeRecord([i,])), range(20000), I.Builder(()))  #276 (line in Coconut source)
    assert I.encode(many).count(b"\n") == 20000  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv_incremental_encoding)  #262 (line in Coconut source)
