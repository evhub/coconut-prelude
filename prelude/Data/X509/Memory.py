#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x917163f

# Compiled with Coconut version 3.4.0-post_dev133
# This file was compiled from ../../../prelude-source/Data/X509/Memory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.X509.Memory (from the crypton-x509-store package): reads keys from PEM
files, such as the ones that openssl and ssh-keygen -m PEM make.

    readKeyFileFromMemory(unIO(readFile("key.pem")).encode())    # [PrivKeyRSA(...)]

Keys that have a password aren't read.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev133', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import base64 as _base64  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #14 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #14 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #15 (line in Coconut source)
from prelude.Data.X509 import PrivKey  #16 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #16 (line in Coconut source)
from prelude.Data.X509 import PubKey  #16 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #16 (line in Coconut source)
from prelude.Data.X509 import PubKeyUnknown  #16 (line in Coconut source)


# ASN.1, in its DER encoding:


#: a tag and its contents, which are more of them if it's a sequence
if TYPE_CHECKING:  #23 (line in Coconut source)
    _Node = _coconut.TypeAliasType("_Node", '(_coconut.typing.Tuple[int, bytes])')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _Node = _coconut_type_alias('_Node', '(_coconut.typing.Tuple[int, bytes])', _coconut.globals())  #23 (line in Coconut source)


_INTEGER, _BITS, _OCTETS, _OID, _SEQUENCE = 0x02, 0x03, 0x04, 0x06, 0x30  #25 (line in Coconut source)


def _nodes(data: bytes) -> _coconut.typing.Sequence[_Node]:  #28 (line in Coconut source)
    """All of the things that are one after another."""  #29 (line in Coconut source)
    if not data:  #30 (line in Coconut source)
        return ()  #31 (line in Coconut source)
    tag, short = data[0], data[1]  #32 (line in Coconut source)
    # (a length that doesn't fit in 7 bits comes after how long it is itself)
    start = 2 + (short & 0x7f if short & 0x80 else 0)  #34 (line in Coconut source)
    size = int.from_bytes(data[2:start], "big") if short & 0x80 else short  #35 (line in Coconut source)
    if start + size > len(data) or short == 0x80:  #36 (line in Coconut source)
        raise ValueError("a key that was cut off")  #37 (line in Coconut source)
    return ((tag, data[start:start + size]), *_nodes(data[start + size:]))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nodes)  #28 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _items(data: bytes) -> _coconut.typing.Sequence[_Node]:  #41 (line in Coconut source)
    """What's in the sequence that something is."""  #42 (line in Coconut source)
    _coconut_case_match_to_0 = _nodes(data)  #43 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #44 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #44 (line in Coconut source)
        contents = _coconut_sentinel  #44 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #44 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #44 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[0] == _SEQUENCE):  #44 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[1]  #44 (line in Coconut source)
            _coconut_case_match_check_0 = True  #44 (line in Coconut source)
    if _coconut_case_match_check_0:  #44 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #44 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #44 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((==_SEQUENCE, contents),)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_nodes)(contents)  #45 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #46 (line in Coconut source)
        raise ValueError("a key that isn't a sequence")  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #41 (line in Coconut source)


def _integers(nodes: _coconut.typing.Sequence[_Node]) -> _coconut.typing.Sequence[int]:  #50 (line in Coconut source)
    return [int.from_bytes(contents, "big", signed=True)  #51 (line in Coconut source)
        for tag, contents in nodes  #52 (line in Coconut source)
        if tag == _INTEGER]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integers)  #50 (line in Coconut source)


def _oid(contents: bytes) -> _coconut.typing.Sequence[int]:  #57 (line in Coconut source)
    """The numbers of an object identifier, which are in base 128, with a bit set on every digit but the last."""  #58 (line in Coconut source)
    numbers = [  #59 (line in Coconut source)
        reduce(lambda n, digit: n * 128 + (digit & 0x7f), part, 0)  #60 (line in Coconut source)
        for part in _re.findall(br"[\x80-\xff]*[\x00-\x7f]", contents, _re.S)]  #61 (line in Coconut source)
    first = min(numbers[0] // 40, 2)  #63 (line in Coconut source)
    return (first, numbers[0] - 40 * first, *numbers[1:])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_oid)  #57 (line in Coconut source)


_RSA = (1, 2, 840, 113549, 1, 1, 1)  #67 (line in Coconut source)


# Keys:


@_coconut_tco  #73 (line in Coconut source)
def _rsa_public(data: bytes) -> PublicKey:  #73 (line in Coconut source)
    n, e = _integers(_items(data))  #74 (line in Coconut source)
    return _coconut_tail_call_of(PublicKey)((n.bit_length() + 7) // 8, n, e)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rsa_public)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _rsa_private(data: bytes) -> PrivateKey:  #78 (line in Coconut source)
    _, n, e, d, p, q, dp, dq, qinv = _integers(_items(data))  #79 (line in Coconut source)
    return _coconut_tail_call_of(PrivateKey)(PublicKey((n.bit_length() + 7) // 8, n, e), d, p, q, dp, dq, qinv)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rsa_private)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _any_public(data: bytes) -> PubKey:  #83 (line in Coconut source)
    (_, algorithm), (_, bits) = _items(data)  #84 (line in Coconut source)
    oid = _oid(_nodes(algorithm)[0][1])  #85 (line in Coconut source)
    # (its first byte is how many bits at the end aren't used)
    if oid == _RSA:  #88 (line in Coconut source)
        return _coconut_tail_call_of(PubKeyRSA)(_rsa_public(bits[1:]))  #88 (line in Coconut source)
    return _coconut_tail_call_of(PubKeyUnknown)(oid, bits[1:])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_public)  #83 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _any_private(data: bytes) -> Maybe[PrivKey]:  #92 (line in Coconut source)
    _, (_, algorithm), (_, key), *_ = _items(data)  #93 (line in Coconut source)
    if _oid(_nodes(algorithm)[0][1]) == _RSA:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PrivKeyRSA(_rsa_private(key)))  #95 (line in Coconut source)
    return nothing  #97 (line in Coconut source)


# PEM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_private)  #92 (line in Coconut source)


def _sections(pem: bytes) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]:  #104 (line in Coconut source)
    """The name of each section, and what's in it, without the ones that are encrypted (which start with headers)."""  #105 (line in Coconut source)
    return [  #106 (line in Coconut source)
        (name.decode(), _base64.b64decode(body))  #107 (line in Coconut source)
        for name, body in _re.findall(  #108 (line in Coconut source)
            br"-----BEGIN ([A-Z0-9 ]+)-----\s([^-:]*)-----END \1-----", pem)]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sections)  #104 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _private(name: str, data: bytes) -> Maybe[PrivKey]:  #114 (line in Coconut source)

        if name == "RSA PRIVATE KEY":  #116 (line in Coconut source)
            return Just(PrivKeyRSA(_rsa_private(data)))  #116 (line in Coconut source)
        if name == "PRIVATE KEY":  #117 (line in Coconut source)
            return _any_private(data)  #117 (line in Coconut source)
        return nothing  #118 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('1 name, data', {"name": 'str', "data": 'bytes', "return": 'Maybe[PrivKey]'})  #114 (line in Coconut source)
    def _private(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                if _coconut_match_args[0] == "RSA PRIVATE KEY":  #116 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #116 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_1  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                data = _coconut_match_set_name_data  #116 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyRSA(_rsa_private(data)))  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if _coconut_match_args[0] == "PRIVATE KEY":  #117 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #117 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_2  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                data = _coconut_match_set_name_data  #117 (line in Coconut source)

                return _coconut_tail_call_of(_any_private)(data)  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)

                return nothing  #118 (line in Coconut source)



        if _coconut_match_check_0 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _private', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _public(name: str, data: bytes) -> Maybe[PubKey]:  #121 (line in Coconut source)

        if name == "RSA PUBLIC KEY":  #123 (line in Coconut source)
            return Just(PubKeyRSA(_rsa_public(data)))  #123 (line in Coconut source)
        if name == "PUBLIC KEY":  #124 (line in Coconut source)
            return Just(_any_public(data))  #124 (line in Coconut source)
        return nothing  #125 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('1 name, data', {"name": 'str', "data": 'bytes', "return": 'Maybe[PubKey]'})  #121 (line in Coconut source)
    def _public(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                if _coconut_match_args[0] == "RSA PUBLIC KEY":  #123 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #123 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_3  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                data = _coconut_match_set_name_data  #123 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PubKeyRSA(_rsa_public(data)))  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                if _coconut_match_args[0] == "PUBLIC KEY":  #124 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #124 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_4  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                data = _coconut_match_set_name_data  #124 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_any_public(data))  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2:  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)

                return nothing  #125 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _public', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)

def _each(read: _coconut.typing.Callable[[str, bytes], Maybe[_coconut_typevar_A_0]], pem: bytes) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #128 (line in Coconut source)
    def one(section: (_coconut.typing.Tuple[str, bytes])) -> Maybe[_coconut_typevar_A_0]:  #129 (line in Coconut source)
        try:  #130 (line in Coconut source)
            return read(*section)  #131 (line in Coconut source)
        except (ValueError, IndexError):  #132 (line in Coconut source)
            return nothing  #133 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes, "Maybe": lambda: Maybe, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #129 (line in Coconut source)


    return [*catMaybes(map(one, _sections(pem))),]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #128 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def readKeyFileFromMemory(pem: bytes) -> _coconut.typing.Sequence[PrivKey]:  #138 (line in Coconut source)
    """
    readKeyFileFromMemory :: ByteString -> [PrivKey]
    -- every private key that can be read
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_each)(_private, pem)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readKeyFileFromMemory)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def readPubKeyFileFromMemory(pem: bytes) -> _coconut.typing.Sequence[PubKey]:  #146 (line in Coconut source)
    """
    readPubKeyFileFromMemory :: ByteString -> [PubKey]
    -- every public key that can be read
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_each)(_public, pem)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPubKeyFileFromMemory)  #146 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "readKeyFileFromMemory",  #155 (line in Coconut source)
    "readPubKeyFileFromMemory"]  #156 (line in Coconut source)
