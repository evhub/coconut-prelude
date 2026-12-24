#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e407ff0

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_uuid_hashable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.UUID, Data.Hashable, Data.ByteString.Base16, and Data.ByteString.Base64."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import base64  #3 (line in Coconut source)
import random as _random  #4 (line in Coconut source)
import subprocess  #5 (line in Coconut source)
import sys  #6 (line in Coconut source)
import uuid as _uuid  #7 (line in Coconut source)

if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

import prelude.Data.Aeson as A  #11 (line in Coconut source)
import prelude.Data.ByteString.Base16 as B16  #12 (line in Coconut source)
import prelude.Data.ByteString.Base64 as B64  #13 (line in Coconut source)
import prelude.Data.ByteString.Base64.URL as B64U  #14 (line in Coconut source)
import prelude.Data.UUID as U  #15 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #16 (line in Coconut source)
from prelude.base.read import read  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.Binary import decode  #20 (line in Coconut source)
from prelude.Data.Binary import encode  #20 (line in Coconut source)
from prelude.Data.Either import isLeft  #21 (line in Coconut source)
from prelude.Data.Hashable import hash  #22 (line in Coconut source)
from prelude.Data.Hashable import hashUsing  #22 (line in Coconut source)
from prelude.Data.Hashable import hashWithSalt  #22 (line in Coconut source)
from prelude.Data.Hashable import hashed  #22 (line in Coconut source)
from prelude.Data.Hashable import hashedHash  #22 (line in Coconut source)
from prelude.Data.Hashable import mapHashed  #22 (line in Coconut source)
from prelude.Data.Hashable import traverseHashed  #22 (line in Coconut source)
from prelude.Data.Hashable import unhashed  #22 (line in Coconut source)
from prelude.Data.UUID import UUID  #32 (line in Coconut source)
from prelude.Data.UUID.Util import MAC  #33 (line in Coconut source)
from prelude.Data.UUID.Util import extractMac  #33 (line in Coconut source)
from prelude.Data.UUID.Util import extractTime  #33 (line in Coconut source)
from prelude.Data.UUID.Util import pack  #33 (line in Coconut source)
from prelude.Data.UUID.Util import setTime  #33 (line in Coconut source)
from prelude.Data.UUID.Util import unpack  #33 (line in Coconut source)
from prelude.Data.UUID.Util import version  #33 (line in Coconut source)
from prelude.Data.UUID.V1 import nextUUID  #34 (line in Coconut source)
from prelude.Data.UUID.V3 import generateNamed as generateV3  #35 (line in Coconut source)
from prelude.Data.UUID.V4 import nextRandom  #36 (line in Coconut source)
from prelude.Data.UUID.V5 import generateNamed as generateV5  #37 (line in Coconut source)
from prelude.Data.UUID.V5 import namespaceDNS  #37 (line in Coconut source)
from prelude.Data.UUID.V5 import namespaceURL  #37 (line in Coconut source)
from prelude.Text.Read import readMaybe  #38 (line in Coconut source)
from prelude.System.Random import mkStdGen  #39 (line in Coconut source)
from prelude.System.Random import random  #39 (line in Coconut source)

_text = "a5ca8566-d9c5-4835-99c8-e1f13e73b5e2"  #41 (line in Coconut source)
_bytes = b"\xa5\xca\x85\x66\xd9\xc5\x48\x35\x99\xc8\xe1\xf1\x3e\x73\xb5\xe2"  #42 (line in Coconut source)
_sample = U.fromWords(0xA5CA8566, 0xD9C54835, 0x99C8E1F1, 0x3E73B5E2)  #43 (line in Coconut source)


def test_uuid_forms() -> None:  #46 (line in Coconut source)
    assert U.toString(U.nil) == "00000000-0000-0000-0000-000000000000" and U.null(U.nil) and not U.null(_sample)  #47 (line in Coconut source)
    assert U.fromString(_text) == Just(_sample) == U.fromString(_text.upper()) == U.fromByteString(_bytes)  #48 (line in Coconut source)
    assert (show(_sample), U.toByteString(_sample), U.toASCIIBytes(_sample)) == (_text, _bytes, _text.encode())  #49 (line in Coconut source)
    assert (  #50 (line in Coconut source)
        U.toWords(_sample) == (0xA5CA8566, 0xD9C54835, 0x99C8E1F1, 0x3E73B5E2)  #51 (line in Coconut source)
        and U.fromWords64(*U.toWords64(_sample)) == _sample)  #52 (line in Coconut source)
    bad = ["", _text[1:], _text + "0", _text.replace("-", ""), _text.replace("a", "g"), "{" + _text + "}"]  #54 (line in Coconut source)
    assert [U.fromString(s) for s in bad] == [nothing,] * len(bad) and U.fromByteString(_bytes[1:]) == nothing  #55 (line in Coconut source)
    assert U.fromASCIIBytes(_text.encode()) == Just(_sample) and sorted([_sample, U.nil]) == [U.nil, _sample]  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_forms)  #46 (line in Coconut source)


def test_uuid_instances() -> None:  #59 (line in Coconut source)
    assert read(show(_sample), UUID) == _sample and readMaybe("a5ca8566", UUID) == nothing  #60 (line in Coconut source)
    assert encode(_sample) == _bytes and decode(UUID, _bytes) == _sample  #61 (line in Coconut source)
    assert A.encode([_sample,]) == f'["{_text}"]'.encode() and A.decode(T.List[UUID], f'["{_text}"]') == Just([_sample,])  #62 (line in Coconut source)
    assert A.decode(T.Dict[UUID, int], f'{{"{_text}": 1}}') == Just({_sample: 1}) and A.decode(UUID, '"x"') == nothing  #63 (line in Coconut source)
    first, gen = random(UUID, mkStdGen(1))  #64 (line in Coconut source)
    assert version(first) == 4 and first != random(UUID, gen)[0] and first == random(UUID, mkStdGen(1))[0]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_instances)  #59 (line in Coconut source)


def test_uuid_versions() -> None:  #68 (line in Coconut source)
    v4 = unsafePerformIO(nextRandom())  #69 (line in Coconut source)
    assert version(v4) == 4 and _uuid.UUID(show(v4)).variant == _uuid.RFC_4122 and v4 != unsafePerformIO(nextRandom())  #70 (line in Coconut source)
    _coconut_match_to_0 = unsafePerformIO(nextUUID())  #71 (line in Coconut source)
    _coconut_match_check_0 = False  #71 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_match_set_name_v1 = _coconut_sentinel  #71 (line in Coconut source)
        v1 = _coconut_sentinel  #71 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #71 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #71 (line in Coconut source)
            _coconut_match_set_name_v1 = _coconut_match_temp_0[0]  #71 (line in Coconut source)
            _coconut_match_check_0 = True  #71 (line in Coconut source)
    if _coconut_match_check_0:  #71 (line in Coconut source)
        v1 = _coconut_match_set_name_v1  #71 (line in Coconut source)
    if _coconut_match_check_0 is False:  #71 (line in Coconut source)
        raise _coconut_MatchError('Just(v1) = unsafePerformIO(nextUUID())', _coconut_match_to_0)  #71 (line in Coconut source)

    assert version(v1) == 1 and extractTime(v1) == Just(_uuid.UUID(show(v1)).time)  #72 (line in Coconut source)
    assert extractMac(v1) == Just(MAC(*U.toByteString(v1)[10:])) and extractMac(v4) == nothing == extractTime(v4)  #73 (line in Coconut source)
    _coconut_match_to_1 = setTime(v1, 12345678901234567)  #74 (line in Coconut source)
    _coconut_match_check_1 = False  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_match_set_name_old = _coconut_sentinel  #74 (line in Coconut source)
        old = _coconut_sentinel  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just):  #74 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_match_temp_1[0]  #74 (line in Coconut source)
            _coconut_match_check_1 = True  #74 (line in Coconut source)
    if _coconut_match_check_1:  #74 (line in Coconut source)
        old = _coconut_match_set_name_old  #74 (line in Coconut source)
    if _coconut_match_check_1 is False:  #74 (line in Coconut source)
        raise _coconut_MatchError('Just(old) = setTime(v1, 12345678901234567)', _coconut_match_to_1)  #74 (line in Coconut source)

    assert extractTime(old) == Just(12345678901234567) and version(old) == 1 and setTime(v4, 1) == nothing  #75 (line in Coconut source)
    assert pack(unpack(v4)) == v4 and show(MAC(0, 1, 2, 3, 4, 255)) == "00:01:02:03:04:ff"  #76 (line in Coconut source)
    assert show(generateV5(namespaceDNS, b"python.org")) == str(_uuid.uuid5(_uuid.NAMESPACE_DNS, "python.org"))  #77 (line in Coconut source)
    assert show(generateV3(namespaceURL, [97, 98])) == str(_uuid.uuid3(_uuid.NAMESPACE_URL, "ab"))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_versions)  #68 (line in Coconut source)


def test_base16() -> None:  #81 (line in Coconut source)
    assert (  #82 (line in Coconut source)
        B16.encode(b"foo\xff") == b"666f6fff"  #83 (line in Coconut source)
        and B16.decode(b"666F6fff") == Right(b"foo\xff")  #84 (line in Coconut source)
        and B16.decode(b"") == Right(b""))  #85 (line in Coconut source)
    assert B16.decode(b"66quux") == Left("invalid character at offset: 2") and B16.decode(b"666") == Left(  #87 (line in Coconut source)
        "invalid bytestring size")  #88 (line in Coconut source)
    assert B16.decode(b"66 6f1") == Left("invalid character at offset: 2") and B16.decodeLenient(b"66 6fz6") == b"fo"  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base16)  #81 (line in Coconut source)


def test_base64() -> None:  #93 (line in Coconut source)
    gen = _random.Random(1)  #94 (line in Coconut source)
    samples = [gen.randbytes(n) for n in range(40)]  #95 (line in Coconut source)
    assert [B64.encode(bs) for bs in samples] == [base64.b64encode(bs) for bs in samples]  #96 (line in Coconut source)
    assert [B64.decode(B64.encode(bs)) for bs in samples] == [Right(bs) for bs in samples]  #97 (line in Coconut source)
    assert [B64U.decode(B64U.encodeUnpadded(bs)) for bs in samples] == [Right(bs) for bs in samples]  #98 (line in Coconut source)
    assert [B64U.decodePadded(B64U.encode(bs)) for bs in samples] == [Right(bs) for bs in samples]  #99 (line in Coconut source)
    assert [B64.decodeLenient(b"\n".join((bytes([b,]) for b in B64.encode(bs)))) for bs in samples] == samples  #100 (line in Coconut source)
    assert [B64U.decodeLenient(B64U.encodeUnpadded(bs) + b"!") for bs in samples] == samples  #101 (line in Coconut source)
    assert B64U.encode(b"\xfb\xff") == b"-_8=" and B64.encode(b"\xfb\xff") == b"+/8="  #102 (line in Coconut source)
    assert B64.decode(b"-_8=") == Left("invalid character at offset: 0") == B64U.decode(b"+/8=")  #103 (line in Coconut source)
    assert B64.decode(b"Zg") == Left("Base64-encoded bytestring is unpadded or has invalid padding")  #104 (line in Coconut source)
    assert B64.decode(b"Zgaaa") == Left("Base64-encoded bytestring has invalid size") == B64U.decode(b"Z")  #105 (line in Coconut source)
    assert B64.decode(b"Zh==") == Left("non-canonical encoding detected at offset: 1")  #106 (line in Coconut source)
    assert B64.decode(b"Z===") == Left("invalid padding at offset: 1") == B64.decode(b"Z=ab")  #107 (line in Coconut source)
    assert B64U.decodeUnpadded(b"Zg") == Right(b"f") and isLeft(B64U.decodeUnpadded(b"Zg=="))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base64)  #93 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('x', 'y')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        x: int  #111 (line in Coconut source)
        y: int  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #111 (line in Coconut source)


def test_hashable() -> None:  #114 (line in Coconut source)
    values = [  #115 (line in Coconut source)
        0, 1, -1, 2**70, 1.5, "", "a", "b", b"\x00", [], [1,], [[1,],], [1, 2], [2, 1], (1, 2, 3), {}, {"a": 1}, {"a": 2},  #116 (line in Coconut source)
        _coconut.frozenset([1, 2]), Just(1), nothing, Just("a"), Left(1), Right(1), Point(1, 2), Point(2, 1), _sample]  #117 (line in Coconut source)
    assert len(_coconut.frozenset([*map(hash, values)])) == len(values) and all((-2**63 <= hash(x) < 2**63 for x in values))  #119 (line in Coconut source)
    assert hash(1) == hash(1.0) == hash(True) and hash({"a": 1, "b": 2}) == hash({"b": 2, "a": 1})  #120 (line in Coconut source)
    assert hashWithSalt(1, "a") != hashWithSalt(2, "a") and hashUsing(len, 3, "abc") == hashWithSalt(3, 3)  #121 (line in Coconut source)
    code = "from prelude.Data.Hashable import *; print(hash(['a', ('b', 1.5)]))"  #122 (line in Coconut source)
    assert int(subprocess.run([sys.executable, "-c", code], capture_output=True, check=True).stdout) == hash(  #123 (line in Coconut source)
        ["a", ("b", 1.5)])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashable)  #114 (line in Coconut source)


def test_hashed() -> None:  #128 (line in Coconut source)
    h = hashed(("a", 1))  #129 (line in Coconut source)
    assert unhashed(h) == ("a", 1) and hashedHash(h) == hash(("a", 1)) and h == hashed(("a", 1)) != hashed(("a", 2))  #130 (line in Coconut source)
    assert mapHashed(_coconut.operator.itemgetter((1)), h) == hashed(1) and traverseHashed(lambda x: Just(x[0]), h) == Just(hashed("a"))  #131 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        show(h) == show(("a", 1))  #133 (line in Coconut source)
        and {h: 1}[hashed(("a", 1))] == 1  #134 (line in Coconut source)
        and hashWithSalt(1, h) == hashWithSalt(1, hashed(("a", 1))))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashed)  #128 (line in Coconut source)
