#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe50ba838

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/LibPQ/Auth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.LibPQ.Auth: answers to a server that asks for a password:
hashed with MD5, or proven to be known with SCRAM-SHA-256 (RFC 5802 and 7677).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import base64 as _base64  #6 (line in Coconut source)
import hashlib as _hashlib  #7 (line in Coconut source)
import hmac as _hmac  #8 (line in Coconut source)
import secrets as _secrets  #9 (line in Coconut source)
import stringprep as _stringprep  #10 (line in Coconut source)
import unicodedata as _unicodedata  #11 (line in Coconut source)


class AuthenticationError(Exception):  #14 (line in Coconut source)
    """The server can't be logged in to, or isn't the one that knows the password."""  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def _md5(data: bytes) -> bytes:  #18 (line in Coconut source)
    return _coconut_tail_call_of(_hashlib.md5(data).hexdigest().encode)()  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_md5)  #18 (line in Coconut source)


def md5_password(user: bytes, password: bytes, salt: bytes) -> bytes:  #21 (line in Coconut source)
    return b"md5" + _md5(_md5(password + user) + salt)  #22 (line in Coconut source)


# SCRAM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(md5_password)  #21 (line in Coconut source)


_PROHIBITED = (  #28 (line in Coconut source)
    _stringprep.in_table_a1,  #29 (line in Coconut source)
    _stringprep.in_table_c12,  #30 (line in Coconut source)
    _stringprep.in_table_c21_c22,  #31 (line in Coconut source)
    _stringprep.in_table_c3,  #32 (line in Coconut source)
    _stringprep.in_table_c4,  #33 (line in Coconut source)
    _stringprep.in_table_c5,  #34 (line in Coconut source)
    _stringprep.in_table_c6,  #35 (line in Coconut source)
    _stringprep.in_table_c7,  #36 (line in Coconut source)
    _stringprep.in_table_c8,  #37 (line in Coconut source)
    _stringprep.in_table_c9)  #38 (line in Coconut source)


def _mixes_directions(text: str) -> bool:  #42 (line in Coconut source)
    _coconut_where_right_0 = [*map(_stringprep.in_table_d1, text),]  #45 (line in Coconut source)


    return any(_coconut_where_right_0) and (  #42 (line in Coconut source)
        any(map(_stringprep.in_table_d2, text)) or not (_coconut_where_right_0[0] and _coconut_where_right_0[-1]))  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mixes_directions)  #42 (line in Coconut source)


def saslprep(password: str) -> str:  #48 (line in Coconut source)
    """The form that a password is compared in (RFC 4013), or itself if it has something that's not allowed."""  #49 (line in Coconut source)
    if password.isascii():  #50 (line in Coconut source)
        return password  #51 (line in Coconut source)
    prepared = _unicodedata.normalize("NFKC", "".join(  #52 (line in Coconut source)
        (" " if _stringprep.in_table_c12(c) else c  #53 (line in Coconut source)
        for c in password if not _stringprep.in_table_b1(c))))  #54 (line in Coconut source)
    bad = any((prohibited(c) for c in prepared for prohibited in _PROHIBITED))  #56 (line in Coconut source)
    return password if not prepared or bad or _mixes_directions(prepared) else prepared  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saslprep)  #48 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _hmac_of(key: bytes, message: bytes) -> bytes:  #60 (line in Coconut source)
    return _coconut_tail_call_of(_hmac.new(  #60 (line in Coconut source)
        key, message, "sha256"  #61 (line in Coconut source)
        ).digest)()  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hmac_of)  #60 (line in Coconut source)


def _attributes(message: bytes) -> dict[bytes, bytes]:  #65 (line in Coconut source)
    return {part[:1]: part[2:] for part in message.split(b",")}  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #65 (line in Coconut source)


class Scram(_coconut.NamedTuple("Scram", [("password", 'str'), ("nonce", 'bytes')])):  #70 (line in Coconut source)
    """One conversation, whose nonce isn't ever used again."""  #71 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('password', 'nonce')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        password: str  #70 (line in Coconut source)
        nonce: bytes  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (password, nonce,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    @staticmethod  #73 (line in Coconut source)
    def new(password: str) -> Scram:  #74 (line in Coconut source)
        return Scram(  #74 (line in Coconut source)
            password, _base64.b64encode(_secrets.token_bytes(18)))  #75 (line in Coconut source)


    @property  #78 (line in Coconut source)
    def _first_bare(self) -> bytes:  #79 (line in Coconut source)
        return b"n=,r=" + self.nonce  #79 (line in Coconut source)


    @property  #81 (line in Coconut source)
    def first(self) -> bytes:  #82 (line in Coconut source)
        """The first message (which says that this can't bind the channel)."""  #83 (line in Coconut source)
        return b"n,," + self._first_bare  #84 (line in Coconut source)


    def answer(self, challenge: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #86 (line in Coconut source)
        """The proof for the server's first message, and what its last one has to be."""  #87 (line in Coconut source)
        given = _attributes(challenge)  #88 (line in Coconut source)
        if not given.get(b"r", b"").startswith(self.nonce) or b"m" in given:  #89 (line in Coconut source)
            raise AuthenticationError(  #90 (line in Coconut source)
                "the server's SCRAM message isn't an answer to ours")  #91 (line in Coconut source)
        salted = _hashlib.pbkdf2_hmac(  #93 (line in Coconut source)
            "sha256",  #94 (line in Coconut source)
            saslprep(self.password).encode(),  #95 (line in Coconut source)
            _base64.b64decode(given[b"s"]),  #96 (line in Coconut source)
            int(given[b"i"]))  #97 (line in Coconut source)
        client_key = _hmac_of(salted, b"Client Key")  #99 (line in Coconut source)
        # (biws is n,, in base64)
        last = b"c=biws,r=" + given[b"r"]  #101 (line in Coconut source)
        signed = b",".join([self._first_bare, challenge, last])  #102 (line in Coconut source)
        signature = _hmac_of(_hashlib.sha256(client_key).digest(), signed)  #103 (line in Coconut source)
        proof = bytes((x ^ y for x, y in zip(client_key, signature)))  #104 (line in Coconut source)
        expected = _hmac_of(_hmac_of(salted, b"Server Key"), signed)  #105 (line in Coconut source)
        return (last + b",p=" + _base64.b64encode(proof), b"v=" + _base64.b64encode(expected))  #107 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('password', 'nonce'))  #106 (line in Coconut source)

__all__ = [  #111 (line in Coconut source)
    "AuthenticationError", "md5_password", "saslprep", "Scram"]  #112 (line in Coconut source)
