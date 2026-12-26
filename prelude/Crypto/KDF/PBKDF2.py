#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48770145

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Crypto/KDF/PBKDF2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.KDF.PBKDF2 (the crypton package): keys out of passwords, by hashing
them so many times that it takes long to try many. Crypto.KDF.Scrypt takes
memory too, which is better.

    generate(prfHMAC(SHA256()), Parameters(600_000, 32), password, salt)

This module is meant to be imported qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import hashlib  #11 (line in Coconut source)

from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import _names  #13 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import finalize  #14 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import initialize  #14 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import update  #14 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #15 (line in Coconut source)
from prelude.Data.ByteArray import convert  #15 (line in Coconut source)


class Parameters(_coconut.NamedTuple("Parameters", [("iterCounts", 'int'), ("outputLength", 'int')])):  #18 (line in Coconut source)
    """
    data Parameters = Parameters {iterCounts :: Int, outputLength :: Int}
    -- how many times to hash, and how many bytes to make
    """  #22 (line in Coconut source)


    #: type PRF password = password -> ByteString -> ByteString
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('iterCounts', 'outputLength')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        iterCounts: int  #18 (line in Coconut source)
        outputLength: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (iterCounts, outputLength,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('iterCounts', 'outputLength'))  #18 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    PRF = _coconut.TypeAliasType("PRF", '_coconut.typing.Callable[[ByteArrayAccess], _coconut.typing.Callable[[bytes], bytes]]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    PRF = _coconut_type_alias('PRF', '_coconut.typing.Callable[[ByteArrayAccess], _coconut.typing.Callable[[bytes], bytes]]', _coconut.globals())  #26 (line in Coconut source)



class _HMAC(_coconut.NamedTuple("_HMAC", [("alg", 'HashAlgorithm')])):  #29 (line in Coconut source)
    """The PRF of an HMAC, which generate can recognize."""  #30 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('alg',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        alg: HashAlgorithm  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alg,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __call__(self, password: ByteArrayAccess) -> _coconut.typing.Callable[[bytes], bytes]:  #32 (line in Coconut source)
        ctx = initialize(self.alg, password)  #33 (line in Coconut source)
        return lambda b: convert(finalize(update(ctx, b)))  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alg',))  #34 (line in Coconut source)

def prfHMAC(alg: HashAlgorithm) -> PRF:  #37 (line in Coconut source)
    """
    prfHMAC :: (HashAlgorithm a, ByteArrayAccess password) => a -> PRF password
    """  #40 (line in Coconut source)
    return _HMAC(alg)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prfHMAC)  #37 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def generate(prf: PRF, params: Parameters, password: ByteArrayAccess, salt: ByteArrayAccess) -> bytes:  #44 (line in Coconut source)
        """
    generate :: (ByteArrayAccess password, ByteArrayAccess salt, ByteArray ba) => PRF password -> Parameters -> password -> salt -> ba
    """  #44 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #44 (line in Coconut source)
            if _coconut.isinstance(params, Parameters):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(params)  #44 (line in Coconut source)
        if _coconut.isinstance(prf, _HMAC) and _coconut.isinstance(params,  #56 (line in Coconut source)
            Parameters):  #57 (line in Coconut source)
            alg = prf.alg  #56 (line in Coconut source)
            _coconut_case_iterations_0 = params.iterCounts  #59 (line in Coconut source)
            _coconut_case_size_0 = params.outputLength  #59 (line in Coconut source)
            if type(alg) in _names and _coconut_case_size_0 > 0:  #59 (line in Coconut source)
                return hashlib.pbkdf2_hmac(  #61 (line in Coconut source)
                    _names[type(alg)], convert(password), convert(salt), _coconut_case_iterations_0, _coconut_case_size_0)  #62 (line in Coconut source)
        if _coconut.isinstance(params, Parameters):  #64 (line in Coconut source)
            _coconut_case_iterations_1 = params.iterCounts  #64 (line in Coconut source)
            _coconut_case_size_1 = params.outputLength  #64 (line in Coconut source)
            return b"".join(_blocks(prf(password), _coconut_case_iterations_1, _coconut_case_size_1, convert(salt)))[:_coconut_case_size_1]  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('2 prf, params, password, salt', {"prf": 'PRF', "params": 'Parameters', "password": 'ByteArrayAccess', "salt": 'ByteArrayAccess', "return": 'bytes'})  #44 (line in Coconut source)
    def generate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    generate :: (ByteArrayAccess password, ByteArrayAccess salt, ByteArray ba) => PRF password -> Parameters -> password -> salt -> ba
    """  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        # (hashlib's is much faster)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("password" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("salt" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("password")  #55 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("salt")  #55 (line in Coconut source)
                if (  #55 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_0, _HMAC)) and (_coconut.isinstance(_coconut_match_temp_1, Parameters)):  #56 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _HMAC and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _HMAC, '_HMAC', 1)  #55 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Parameters and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, Parameters, 'Parameters', 2)  #55 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_2  #55 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_3  #55 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_5 is not None):  #55 (line in Coconut source)
                        _coconut_match_set_name_alg = _coconut_match_temp_4[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_iterations = _coconut_match_temp_5[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_5[1]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #55 (line in Coconut source)
                iterations = _coconut_match_set_name_iterations  #55 (line in Coconut source)
                size = _coconut_match_set_name_size  #55 (line in Coconut source)
                password = _coconut_match_set_name_password  #55 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #55 (line in Coconut source)
                if type(alg) in _names and size > 0:  #59 (line in Coconut source)

                    return _coconut_tail_call_of(hashlib.pbkdf2_hmac)(  #61 (line in Coconut source)
                        _names[type(alg)], convert(password), convert(salt), iterations, size)  #62 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_0 = False  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("prf" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("password" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("salt" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_set_name_prf = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("password")  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("salt")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Parameters):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Parameters and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Parameters, 'Parameters', 2)  #64 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_7  #64 (line in Coconut source)
                    _coconut_match_set_name_salt = _coconut_match_temp_8  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_iterations = _coconut_match_temp_9[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_9[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                prf = _coconut_match_set_name_prf  #64 (line in Coconut source)
                iterations = _coconut_match_set_name_iterations  #64 (line in Coconut source)
                size = _coconut_match_set_name_size  #64 (line in Coconut source)
                password = _coconut_match_set_name_password  #64 (line in Coconut source)
                salt = _coconut_match_set_name_salt  #64 (line in Coconut source)

                return b"".join(_blocks(prf(password), iterations, size, convert(salt)))[:size]  #65 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def generate', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




def _blocks(prf: _coconut.typing.Callable[[bytes], bytes], iterations: int, size: int, salt: bytes) -> _coconut.typing.Iterable[bytes]:  #68 (line in Coconut source)
    return (  #69 (line in Coconut source)
        _block(prf, iterations, salt + i.to_bytes(4, "big"))  #70 (line in Coconut source)
        for i in range(1, -(-size // len(prf(b""))) + 1))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _block(prf: _coconut.typing.Callable[[bytes], bytes], iterations: int, start: bytes) -> bytes:  #75 (line in Coconut source)
    """What the hash of the start, the hash of that, and so on add up to."""  #76 (line in Coconut source)
    _coconut_where_hashes_0 = _coconut_iter_getitem(iterate(prf, prf(start)), _coconut.slice(None, iterations))  #78 (line in Coconut source)
    _coconut_where_total_0 = reduce((_coconut.operator.xor), map(_coconut_complex_partial(int.from_bytes, {1: "big"}, 2, ()), _coconut_where_hashes_0), 0)  #79 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_total_0.to_bytes)(len(prf(b"")), "big")  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def fastPBKDF2_SHA1(  #82 (line in Coconut source)
    params: Parameters,  #83 (line in Coconut source)
    password: ByteArrayAccess,  #84 (line in Coconut source)
    salt: ByteArrayAccess  #85 (line in Coconut source)
    ) -> bytes:  #86 (line in Coconut source)
    """
    fastPBKDF2_SHA1 :: (ByteArrayAccess password, ByteArrayAccess salt, ByteArray out) => Parameters -> password -> salt -> out
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(generate)(prfHMAC(SHA1()), params, password, salt)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastPBKDF2_SHA1)  #82 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def fastPBKDF2_SHA256(  #93 (line in Coconut source)
    params: Parameters,  #94 (line in Coconut source)
    password: ByteArrayAccess,  #95 (line in Coconut source)
    salt: ByteArrayAccess  #96 (line in Coconut source)
    ) -> bytes:  #97 (line in Coconut source)
    """
    fastPBKDF2_SHA256 :: (ByteArrayAccess password, ByteArrayAccess salt, ByteArray out) => Parameters -> password -> salt -> out
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(generate)(prfHMAC(SHA256()), params, password, salt)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastPBKDF2_SHA256)  #93 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def fastPBKDF2_SHA512(  #104 (line in Coconut source)
    params: Parameters,  #105 (line in Coconut source)
    password: ByteArrayAccess,  #106 (line in Coconut source)
    salt: ByteArrayAccess  #107 (line in Coconut source)
    ) -> bytes:  #108 (line in Coconut source)
    """
    fastPBKDF2_SHA512 :: (ByteArrayAccess password, ByteArrayAccess salt, ByteArray out) => Parameters -> password -> salt -> out
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(generate)(prfHMAC(SHA512()), params, password, salt)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastPBKDF2_SHA512)  #104 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "Parameters",  #116 (line in Coconut source)
    "prfHMAC",  #117 (line in Coconut source)
    "generate",  #118 (line in Coconut source)
    "fastPBKDF2_SHA1",  #119 (line in Coconut source)
    "fastPBKDF2_SHA256",  #120 (line in Coconut source)
    "fastPBKDF2_SHA512",  #121 (line in Coconut source)
    "PRF"]  #122 (line in Coconut source)
