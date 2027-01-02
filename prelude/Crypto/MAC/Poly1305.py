#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93b914e2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Crypto/MAC/Poly1305.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.MAC.Poly1305 (the crypton package): a code that only someone who has a key can
have made from a message, which is quick to make. A key is only good for one message.

    throwCryptoError(key(getRandomBytes(32) |> unIO)) |> auth$(?, message)

This module is meant to be imported qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import builtins as _builtins  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Crypto.Error import CryptoError_AuthenticationTagSizeInvalid  #13 (line in Coconut source)
from prelude.Crypto.Error import CryptoError_MacKeyInvalid  #13 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #13 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #13 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #13 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #20 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #20 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #20 (line in Coconut source)
from prelude.Data.ByteArray import convert  #20 (line in Coconut source)


class Key(_coconut.NamedTuple("Key", [("bytes", 'ScrubbedBytes')])):  #28 (line in Coconut source)
    """
    data Key
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('bytes',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        bytes: ScrubbedBytes  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __bytes__(self) -> _builtins.bytes:  #33 (line in Coconut source)
        return _coconut_tail_call_of(convert)(self.bytes)  #33 (line in Coconut source)


    def __repr__(self) -> str:  #35 (line in Coconut source)
        return "<Key>"  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #35 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def key(b: ByteArrayAccess) -> CryptoFailable[Key]:  #38 (line in Coconut source)
        """
    key :: ByteArrayAccess ba => ba -> CryptoFailable Key
    -- 32 bytes
    """  #38 (line in Coconut source)

        if len(convert(b)) == 32:  #44 (line in Coconut source)
            return CryptoPassed(Key(ScrubbedBytes(convert(b))))  #44 (line in Coconut source)
        return CryptoFailed(CryptoError_MacKeyInvalid())  #45 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('0 b', {"b": 'ByteArrayAccess', "return": 'CryptoFailable[Key]'})  #38 (line in Coconut source)
    def key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    key :: ByteArrayAccess ba => ba -> CryptoFailable Key
    -- 32 bytes
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #44 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                b = _coconut_match_set_name_b  #44 (line in Coconut source)
                if len(convert(b)) == 32:  #44 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(Key(ScrubbedBytes(convert(b))))  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_MacKeyInvalid())  #45 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def key', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




class Auth(_coconut.NamedTuple("Auth", [("bytes", 'bytes')])):  #48 (line in Coconut source)
    """
    newtype Auth = Auth Bytes
    -- compared in a time that doesn't tell how much is right
    """  #52 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('bytes',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        bytes: bytes  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    def __bytes__(self) -> _builtins.bytes:  #54 (line in Coconut source)
        return self.bytes  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            return (_coconut.isinstance)(other, Auth) and constEq(self.bytes, T.cast(Auth, other).bytes)  #57 (line in Coconut source)
        else:  #57 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Auth)  #57 (line in Coconut source)
            if not _coconut_tail_operand_0:  #57 (line in Coconut source)
                return _coconut_tail_operand_0  #57 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(self.bytes, T.cast(Auth, other).bytes)  #57 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #59 (line in Coconut source)
        return not self == other  #59 (line in Coconut source)


    def __hash__(self) -> int:  #61 (line in Coconut source)
        return hash(self.bytes)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #61 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def authTag(b: ByteArrayAccess) -> CryptoFailable[Auth]:  #64 (line in Coconut source)
        """
    authTag :: ByteArrayAccess b => b -> CryptoFailable Auth
    -- a code that came from somewhere, if it's 16 bytes
    """  #64 (line in Coconut source)

        if len(convert(b)) == 16:  #70 (line in Coconut source)
            return CryptoPassed(Auth(convert(b)))  #70 (line in Coconut source)
        return CryptoFailed(CryptoError_AuthenticationTagSizeInvalid())  #71 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 b', {"b": 'ByteArrayAccess', "return": 'CryptoFailable[Auth]'})  #64 (line in Coconut source)
    def authTag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    authTag :: ByteArrayAccess b => b -> CryptoFailable Auth
    -- a code that came from somewhere, if it's 16 bytes
    """  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #70 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                b = _coconut_match_set_name_b  #70 (line in Coconut source)
                if len(convert(b)) == 16:  #70 (line in Coconut source)

                    return _coconut_tail_call_of(CryptoPassed)(Auth(convert(b)))  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_1 = False  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)

                return _coconut_tail_call_of(CryptoFailed)(CryptoError_AuthenticationTagSizeInvalid())  #71 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def authTag', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




class State(_coconut.NamedTuple("State", [("r", 'int'), ("s", 'int'), ("sum", 'int'), ("left", 'bytes')])):  #74 (line in Coconut source)
    """
    data State
    -- the code of the bytes so far, which doesn't change: adding more makes a new
    --  one. The key is in r and s, and the bytes after the last whole block in left
    """  #79 (line in Coconut source)

    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('r', 's', 'sum', 'left')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        r: int  #74 (line in Coconut source)
        s: int  #74 (line in Coconut source)
        sum: int  #74 (line in Coconut source)
        left: bytes  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r, s, sum, left,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

    def __repr__(self) -> str:  #81 (line in Coconut source)
        return "<State>"  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r', 's', 'sum', 'left'))  #81 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    Ctx = _coconut.TypeAliasType("Ctx", 'State')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    Ctx = _coconut_type_alias('Ctx', 'State', _coconut.globals())  #84 (line in Coconut source)


_PRIME = 2**130 - 5  #86 (line in Coconut source)


def initialize(k: Key) -> State:  #89 (line in Coconut source)
    """
    initialize :: Key -> State
    """  #92 (line in Coconut source)
    _coconut_where_b_0 = bytes(k)  #99 (line in Coconut source)


    return State(  #93 (line in Coconut source)
        int.from_bytes(_coconut_where_b_0[:16], "little") & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF,  #94 (line in Coconut source)
        int.from_bytes(_coconut_where_b_0[16:], "little"),  #95 (line in Coconut source)
        0,  #96 (line in Coconut source)
        b"")  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialize)  #89 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def update(state: State, b: ByteArrayAccess) -> State:  #102 (line in Coconut source)
    """
    update :: ByteArrayAccess ba => State -> ba -> State
    """  #105 (line in Coconut source)
    _coconut_where_whole_0 = state.left + convert(b)  #107 (line in Coconut source)
    _coconut_where_size_0 = len(_coconut_where_whole_0) // 16 * 16  #108 (line in Coconut source)
    _coconut_where_r_0 = state.r  #109 (line in Coconut source)
    _coconut_where_added_0 = reduce(  #110 (line in Coconut source)
        lambda total, i: (  #111 (line in Coconut source)
            (total + int.from_bytes(_coconut_where_whole_0[i:i + 16], "little") + 2**128)  #112 (line in Coconut source)
            *  #113 (line in Coconut source)
            _coconut_where_r_0 % _PRIME),  #114 (line in Coconut source)
        range(0, _coconut_where_size_0, 16),  #116 (line in Coconut source)
        state.sum)  #117 (line in Coconut source)


    return _coconut_tail_call_of(state._replace)(sum=_coconut_where_added_0, left=_coconut_where_whole_0[_coconut_where_size_0:])  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #102 (line in Coconut source)


def updates(state: State, bs: _coconut.typing.Iterable[ByteArrayAccess]) -> State:  #121 (line in Coconut source)
    """
    updates :: ByteArrayAccess ba => State -> [ba] -> State
    """  #124 (line in Coconut source)
    return reduce(update, bs, state)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updates)  #121 (line in Coconut source)


def finalize(state: State) -> Auth:  #128 (line in Coconut source)
    """
    finalize :: State -> Auth
    """  #131 (line in Coconut source)
    _coconut_where_last_0 = int.from_bytes(state.left + b"\1", "little")  #133 (line in Coconut source)
    _coconut_where_total_0 = (state.sum + _coconut_where_last_0) * state.r % _PRIME if state.left else state.sum  #134 (line in Coconut source)


    return Auth(((_coconut_where_total_0 + state.s) % 2**128).to_bytes(16, "little"))  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalize)  #128 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def auth(k: Key, b: ByteArrayAccess) -> Auth:  #137 (line in Coconut source)
    """
    auth :: ByteArrayAccess ba => Key -> ba -> Auth
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(finalize)(update(initialize(k), b))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auth)  #137 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "Auth",  #145 (line in Coconut source)
    "Ctx",  #146 (line in Coconut source)
    "Key",  #147 (line in Coconut source)
    "State",  #148 (line in Coconut source)
    "auth",  #149 (line in Coconut source)
    "authTag",  #150 (line in Coconut source)
    "finalize",  #151 (line in Coconut source)
    "initialize",  #152 (line in Coconut source)
    "key",  #153 (line in Coconut source)
    "update",  #154 (line in Coconut source)
    "updates"]  #155 (line in Coconut source)
