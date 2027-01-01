#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32519068

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_uuid_hashable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.UUID, Data.Hashable, Data.ByteString.Base16, and Data.ByteString.Base64."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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
from prelude.Data.UUID.V1 import nextUUID  #42 (line in Coconut source)
from prelude.Data.UUID.V3 import generateNamed as generateV3  #43 (line in Coconut source)
from prelude.Data.UUID.V4 import nextRandom  #44 (line in Coconut source)
from prelude.Data.UUID.V5 import generateNamed as generateV5  #45 (line in Coconut source)
from prelude.Data.UUID.V5 import namespaceDNS  #45 (line in Coconut source)
from prelude.Data.UUID.V5 import namespaceURL  #45 (line in Coconut source)
from prelude.Text.Read import readMaybe  #46 (line in Coconut source)
from prelude.System.Random import mkStdGen  #47 (line in Coconut source)
from prelude.System.Random import random  #47 (line in Coconut source)

_text = "a5ca8566-d9c5-4835-99c8-e1f13e73b5e2"  #49 (line in Coconut source)
_bytes = b"\xa5\xca\x85\x66\xd9\xc5\x48\x35\x99\xc8\xe1\xf1\x3e\x73\xb5\xe2"  #50 (line in Coconut source)
_sample = U.fromWords(0xA5CA8566, 0xD9C54835, 0x99C8E1F1, 0x3E73B5E2)  #51 (line in Coconut source)


def test_uuid_forms() -> None:  #54 (line in Coconut source)
    assert (  #55 (line in Coconut source)
        U.toString(U.nil) == "00000000-0000-0000-0000-000000000000"  #56 (line in Coconut source)
        and U.null(U.nil)  #57 (line in Coconut source)
        and not U.null(_sample))  #58 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        U.fromString(_text)  #61 (line in Coconut source)
        == Just(_sample)  #62 (line in Coconut source)
        == U.fromString(_text.upper())  #63 (line in Coconut source)
        == U.fromByteString(_bytes))  #64 (line in Coconut source)
    assert (show(_sample), U.toByteString(_sample), U.toASCIIBytes(_sample)) == (  #66 (line in Coconut source)
        _text, _bytes, _text.encode())  #67 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        U.toWords(_sample) == (0xA5CA8566, 0xD9C54835, 0x99C8E1F1, 0x3E73B5E2)  #70 (line in Coconut source)
        and U.fromWords64(*U.toWords64(_sample)) == _sample)  #71 (line in Coconut source)
    bad = [  #73 (line in Coconut source)
        "",  #74 (line in Coconut source)
        _text[1:],  #75 (line in Coconut source)
        _text + "0",  #76 (line in Coconut source)
        _text.replace("-", ""),  #77 (line in Coconut source)
        _text.replace("a", "g"),  #78 (line in Coconut source)
        "{" + _text + "}"]  #79 (line in Coconut source)
    assert (  #81 (line in Coconut source)
        [U.fromString(s) for s in bad] == [nothing,] * len(bad)  #82 (line in Coconut source)
        and U.fromByteString(_bytes[1:]) == nothing)  #83 (line in Coconut source)
    assert (  #85 (line in Coconut source)
        U.fromASCIIBytes(_text.encode()) == Just(_sample)  #86 (line in Coconut source)
        and sorted([_sample, U.nil]) == [U.nil, _sample])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_forms)  #54 (line in Coconut source)


def test_uuid_instances() -> None:  #91 (line in Coconut source)
    assert (  #92 (line in Coconut source)
        read(show(_sample), UUID) == _sample and readMaybe("a5ca8566", UUID) == nothing)  #93 (line in Coconut source)
    assert encode(_sample) == _bytes and decode(UUID, _bytes) == _sample  #95 (line in Coconut source)
    assert (  #96 (line in Coconut source)
        A.encode([_sample,]) == f'["{_text}"]'.encode()  #97 (line in Coconut source)
        and A.decode(T.List[UUID], f'["{_text}"]') == Just([_sample,]))  #98 (line in Coconut source)
    assert (  #100 (line in Coconut source)
        A.decode(T.Dict[UUID, int], f'{{"{_text}": 1}}') == Just({_sample: 1})  #101 (line in Coconut source)
        and A.decode(UUID, '"x"') == nothing)  #102 (line in Coconut source)
    first, gen = random(UUID, mkStdGen(1))  #104 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        version(first) == 4  #106 (line in Coconut source)
        and first != random(UUID, gen)[0]  #107 (line in Coconut source)
        and first == random(UUID, mkStdGen(1))[0])  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_instances)  #91 (line in Coconut source)


def test_uuid_versions() -> None:  #112 (line in Coconut source)
    v4 = unsafePerformIO(nextRandom())  #113 (line in Coconut source)
    assert (  #114 (line in Coconut source)
        version(v4) == 4  #115 (line in Coconut source)
        and _uuid.UUID(show(v4)).variant == _uuid.RFC_4122  #116 (line in Coconut source)
        and v4 != unsafePerformIO(nextRandom()))  #117 (line in Coconut source)
    _coconut_match_to_0 = unsafePerformIO(nextUUID())  #119 (line in Coconut source)
    _coconut_match_check_0 = False  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_match_set_name_v1 = _coconut.unmatched  #119 (line in Coconut source)
        v1 = _coconut.unmatched  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #119 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #119 (line in Coconut source)
            _coconut_match_set_name_v1 = _coconut_match_temp_0[0]  #119 (line in Coconut source)
            _coconut_match_check_0 = True  #119 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #119 (line in Coconut source)
            _coconut_match_check_0 = None  #119 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Just, 'Just', 1, ())  #119 (line in Coconut source)
    if _coconut_match_check_0:  #119 (line in Coconut source)
        v1 = _coconut_match_set_name_v1  #119 (line in Coconut source)
    if not _coconut_match_check_0:  #119 (line in Coconut source)
        raise _coconut_MatchError('Just(v1) = unsafePerformIO(nextUUID())', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #119 (line in Coconut source)

    assert version(v1) == 1 and extractTime(v1) == Just(_uuid.UUID(show(v1)).time)  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        extractMac(v1) == Just(MAC(*U.toByteString(v1)[10:]))  #122 (line in Coconut source)
        and extractMac(v4) == nothing == extractTime(v4))  #123 (line in Coconut source)
    _coconut_match_to_1 = setTime(v1, 12345678901234567)  #125 (line in Coconut source)
    _coconut_match_check_1 = False  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_match_set_name_old = _coconut.unmatched  #125 (line in Coconut source)
        old = _coconut.unmatched  #125 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #125 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #125 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_match_temp_1[0]  #125 (line in Coconut source)
            _coconut_match_check_1 = True  #125 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #125 (line in Coconut source)
            _coconut_match_check_1 = None  #125 (line in Coconut source)
            _coconut_match_left_out_1 = (_coconut_match_to_1, Just, 'Just', 1, ())  #125 (line in Coconut source)
    if _coconut_match_check_1:  #125 (line in Coconut source)
        old = _coconut_match_set_name_old  #125 (line in Coconut source)
    if not _coconut_match_check_1:  #125 (line in Coconut source)
        raise _coconut_MatchError('Just(old) = setTime(v1, 12345678901234567)', _coconut_match_to_1, (), not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #125 (line in Coconut source)

    assert (  #126 (line in Coconut source)
        extractTime(old) == Just(12345678901234567)  #127 (line in Coconut source)
        and version(old) == 1  #128 (line in Coconut source)
        and setTime(v4, 1) == nothing)  #129 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        pack(unpack(v4)) == v4 and show(MAC(0, 1, 2, 3, 4, 255)) == "00:01:02:03:04:ff")  #132 (line in Coconut source)
    assert show(generateV5(namespaceDNS, b"python.org")) == str(  #134 (line in Coconut source)
        _uuid.uuid5(_uuid.NAMESPACE_DNS, "python.org"))  #135 (line in Coconut source)
    assert show(generateV3(namespaceURL, [97, 98])) == str(  #137 (line in Coconut source)
        _uuid.uuid3(_uuid.NAMESPACE_URL, "ab"))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_uuid_versions)  #112 (line in Coconut source)


def test_base16() -> None:  #142 (line in Coconut source)
    assert (  #143 (line in Coconut source)
        B16.encode(b"foo\xff") == b"666f6fff"  #144 (line in Coconut source)
        and B16.decode(b"666F6fff") == Right(b"foo\xff")  #145 (line in Coconut source)
        and B16.decode(b"") == Right(b""))  #146 (line in Coconut source)
    assert B16.decode(b"66quux") == Left("invalid character at offset: 2") and B16.decode(b"666") == Left(  #148 (line in Coconut source)
        "invalid bytestring size")  #149 (line in Coconut source)
    assert (  #151 (line in Coconut source)
        B16.decode(b"66 6f1") == Left("invalid character at offset: 2")  #152 (line in Coconut source)
        and B16.decodeLenient(b"66 6fz6") == b"fo")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base16)  #142 (line in Coconut source)


def test_base64() -> None:  #157 (line in Coconut source)
    gen = _random.Random(1)  #158 (line in Coconut source)
    samples = [gen.randbytes(n) for n in range(40)]  #159 (line in Coconut source)
    assert [B64.encode(bs) for bs in samples] == [base64.b64encode(bs) for bs in samples]  #160 (line in Coconut source)
    assert [B64.decode(B64.encode(bs)) for bs in samples] == [  #161 (line in Coconut source)
        Right(bs) for bs in samples]  #162 (line in Coconut source)
    assert [B64U.decode(B64U.encodeUnpadded(bs)) for bs in samples] == [  #164 (line in Coconut source)
        Right(bs) for bs in samples]  #165 (line in Coconut source)
    assert [B64U.decodePadded(B64U.encode(bs)) for bs in samples] == [  #167 (line in Coconut source)
        Right(bs) for bs in samples]  #168 (line in Coconut source)
    assert ([  #170 (line in Coconut source)
            B64.decodeLenient(b"\n".join((bytes([b,]) for b in B64.encode(bs))))  #172 (line in Coconut source)
            for bs in samples]  #173 (line in Coconut source)
        == samples)  #175 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        [B64U.decodeLenient(B64U.encodeUnpadded(bs) + b"!") for bs in samples] == samples)  #178 (line in Coconut source)
    assert B64U.encode(b"\xfb\xff") == b"-_8=" and B64.encode(b"\xfb\xff") == b"+/8="  #180 (line in Coconut source)
    assert (  #181 (line in Coconut source)
        B64.decode(b"-_8=")  #182 (line in Coconut source)
        == Left("invalid character at offset: 0")  #183 (line in Coconut source)
        == B64U.decode(b"+/8="))  #184 (line in Coconut source)
    assert B64.decode(b"Zg") == Left(  #186 (line in Coconut source)
        "Base64-encoded bytestring is unpadded or has invalid padding")  #187 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        B64.decode(b"Zgaaa")  #190 (line in Coconut source)
        == Left("Base64-encoded bytestring has invalid size")  #191 (line in Coconut source)
        == B64U.decode(b"Z"))  #192 (line in Coconut source)
    assert B64.decode(b"Zh==") == Left("non-canonical encoding detected at offset: 1")  #194 (line in Coconut source)
    assert (  #195 (line in Coconut source)
        B64.decode(b"Z===")  #196 (line in Coconut source)
        == Left("invalid padding at offset: 1")  #197 (line in Coconut source)
        == B64.decode(b"Z=ab"))  #198 (line in Coconut source)
    assert B64U.decodeUnpadded(b"Zg") == Right(b"f") and isLeft(  #200 (line in Coconut source)
        B64U.decodeUnpadded(b"Zg=="))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base64)  #157 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('x', 'y')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        x: int  #205 (line in Coconut source)
        y: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #205 (line in Coconut source)


def test_hashable() -> None:  #208 (line in Coconut source)
    values = [  #209 (line in Coconut source)
        0,  #210 (line in Coconut source)
        1,  #211 (line in Coconut source)
        -1,  #212 (line in Coconut source)
        2**70,  #213 (line in Coconut source)
        1.5,  #214 (line in Coconut source)
        "",  #215 (line in Coconut source)
        "a",  #216 (line in Coconut source)
        "b",  #217 (line in Coconut source)
        b"\x00", [],  #218 (line in Coconut source)
        [1,], [[1,],],  #220 (line in Coconut source)
        [1, 2],  #222 (line in Coconut source)
        [2, 1],  #223 (line in Coconut source)
        (1, 2, 3), {},  #224 (line in Coconut source)
        {"a": 1},  #226 (line in Coconut source)
        {"a": 2},  #227 (line in Coconut source)
        _coconut.frozenset([1, 2]),  #228 (line in Coconut source)
        Just(1),  #229 (line in Coconut source)
        nothing,  #230 (line in Coconut source)
        Just("a"),  #231 (line in Coconut source)
        Left(1),  #232 (line in Coconut source)
        Right(1),  #233 (line in Coconut source)
        Point(1, 2),  #234 (line in Coconut source)
        Point(2, 1),  #235 (line in Coconut source)
        _sample]  #236 (line in Coconut source)
    assert len(_coconut.frozenset([*map(hash, values)])) == len(values) and all(  #238 (line in Coconut source)
        (-2**63 <= hash(x) < 2**63 for x in values))  #239 (line in Coconut source)
    assert hash(1) == hash(1.0) == hash(True) and hash({"a": 1, "b": 2}) == hash(  #241 (line in Coconut source)
        {"b": 2, "a": 1})  #242 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        hashWithSalt(1, "a") != hashWithSalt(2, "a")  #245 (line in Coconut source)
        and hashUsing(len, 3, "abc") == hashWithSalt(3, 3))  #246 (line in Coconut source)
    code = "from prelude.Data.Hashable import *; print(hash(['a', ('b', 1.5)]))"  #248 (line in Coconut source)
    assert int(subprocess.run([sys.executable, "-c", code], capture_output=True, check=True).stdout) == hash(  #249 (line in Coconut source)
        ["a", ("b", 1.5)])  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashable)  #208 (line in Coconut source)


def test_hashed() -> None:  #254 (line in Coconut source)
    h = hashed(("a", 1))  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        unhashed(h) == ("a", 1)  #257 (line in Coconut source)
        and hashedHash(h) == hash(("a", 1))  #258 (line in Coconut source)
        and h == hashed(("a", 1)) != hashed(("a", 2)))  #259 (line in Coconut source)
    assert (  #261 (line in Coconut source)
        mapHashed(_coconut.operator.itemgetter((1)), h) == hashed(1)  #262 (line in Coconut source)
        and traverseHashed(lambda x: Just(x[0]), h) == Just(hashed("a")))  #263 (line in Coconut source)
    assert (  #265 (line in Coconut source)
        show(h) == show(("a", 1))  #266 (line in Coconut source)
        and {h: 1}[hashed(("a", 1))] == 1  #267 (line in Coconut source)
        and hashWithSalt(1, h) == hashWithSalt(1, hashed(("a", 1))))  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashed)  #254 (line in Coconut source)
