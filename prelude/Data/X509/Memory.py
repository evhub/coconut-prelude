#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85614d74

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import base64 as _base64  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #14 (line in Coconut source)
from prelude.Data.X509 import PrivKey  #15 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #15 (line in Coconut source)
from prelude.Data.X509 import PubKey  #15 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #15 (line in Coconut source)
from prelude.Data.X509.Internal import any_private  #16 (line in Coconut source)
from prelude.Data.X509.Internal import any_public  #16 (line in Coconut source)
from prelude.Data.X509.Internal import ec_private  #16 (line in Coconut source)
from prelude.Data.X509.Internal import rsa_private  #16 (line in Coconut source)
from prelude.Data.X509.Internal import rsa_public  #16 (line in Coconut source)


# PEM:


def _sections(pem: bytes) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bytes])]:  #28 (line in Coconut source)
    """The name of each section, and what's in it, without the ones that are encrypted (which start with headers)."""  #29 (line in Coconut source)
    return [  #30 (line in Coconut source)
        (name.decode(), _base64.b64decode(body))  #31 (line in Coconut source)
        for name, body in _re.findall(  #32 (line in Coconut source)
            br"-----BEGIN ([A-Z0-9 ]+)-----\s([^-:]*)-----END \1-----", pem)]  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sections)  #28 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def _private(name: str, data: bytes) -> Maybe[PrivKey]:  #38 (line in Coconut source)

        if name == "RSA PRIVATE KEY":  #40 (line in Coconut source)
            return Just(PrivKeyRSA(rsa_private(data)))  #40 (line in Coconut source)
        if name == "EC PRIVATE KEY":  #41 (line in Coconut source)
            return Just(ec_private(data))  #41 (line in Coconut source)
        if name == "PRIVATE KEY":  #42 (line in Coconut source)
            return any_private(data)  #42 (line in Coconut source)
        return nothing  #43 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('1 name, data', {"name": 'str', "data": 'bytes', "return": 'Maybe[PrivKey]'})  #38 (line in Coconut source)
    def _private(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                if _coconut_match_args[0] == "RSA PRIVATE KEY":  #40 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #40 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_0  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                data = _coconut_match_set_name_data  #40 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PrivKeyRSA(rsa_private(data)))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                if _coconut_match_args[0] == "EC PRIVATE KEY":  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #41 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_1  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                data = _coconut_match_set_name_data  #41 (line in Coconut source)

                return _coconut_tail_call_of(Just)(ec_private(data))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                if _coconut_match_args[0] == "PRIVATE KEY":  #42 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #42 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_2  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                data = _coconut_match_set_name_data  #42 (line in Coconut source)

                return _coconut_tail_call_of(any_private)(data)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2:  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                return nothing  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _private', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _public(name: str, data: bytes) -> Maybe[PubKey]:  #46 (line in Coconut source)

        if name == "RSA PUBLIC KEY":  #48 (line in Coconut source)
            return Just(PubKeyRSA(rsa_public(data)))  #48 (line in Coconut source)
        if name == "PUBLIC KEY":  #49 (line in Coconut source)
            return Just(any_public(data))  #49 (line in Coconut source)
        return nothing  #50 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('1 name, data', {"name": 'str', "data": 'bytes', "return": 'Maybe[PubKey]'})  #46 (line in Coconut source)
    def _public(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                if _coconut_match_args[0] == "RSA PUBLIC KEY":  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #48 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_3  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                data = _coconut_match_set_name_data  #48 (line in Coconut source)

                return _coconut_tail_call_of(Just)(PubKeyRSA(rsa_public(data)))  #48 (line in Coconut source)

        if not _coconut_match_check_1:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("data" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                if _coconut_match_args[0] == "PUBLIC KEY":  #49 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("data")  #49 (line in Coconut source)
                    _coconut_match_set_name_data = _coconut_match_temp_4  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                data = _coconut_match_set_name_data  #49 (line in Coconut source)

                return _coconut_tail_call_of(Just)(any_public(data))  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)

                return nothing  #50 (line in Coconut source)



        if _coconut_match_check_1 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _public', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)

def _each(read: _coconut.typing.Callable[[str, bytes], Maybe[_coconut_typevar_A_0]], pem: bytes) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #53 (line in Coconut source)
    def one(section: (_coconut.typing.Tuple[str, bytes])) -> Maybe[_coconut_typevar_A_0]:  #54 (line in Coconut source)
        try:  #55 (line in Coconut source)
            return read(*section)  #56 (line in Coconut source)
        except (ValueError, IndexError, KeyError):  #57 (line in Coconut source)
            return nothing  #58 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes, "Maybe": lambda: Maybe, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #54 (line in Coconut source)


    return [*catMaybes(map(one, _sections(pem))),]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #53 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def readKeyFileFromMemory(pem: bytes) -> _coconut.typing.Sequence[PrivKey]:  #63 (line in Coconut source)
    """
    readKeyFileFromMemory :: ByteString -> [PrivKey]
    -- every private key that can be read
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_each)(_private, pem)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readKeyFileFromMemory)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def readPubKeyFileFromMemory(pem: bytes) -> _coconut.typing.Sequence[PubKey]:  #71 (line in Coconut source)
    """
    readPubKeyFileFromMemory :: ByteString -> [PubKey]
    -- every public key that can be read
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_each)(_public, pem)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPubKeyFileFromMemory)  #71 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "readKeyFileFromMemory",  #80 (line in Coconut source)
    "readPubKeyFileFromMemory"]  #81 (line in Coconut source)
