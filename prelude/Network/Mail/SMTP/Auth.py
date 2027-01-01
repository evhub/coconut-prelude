#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeccf95e5

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Network/Mail/SMTP/Auth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Mail.SMTP.Auth (the smtp-mail package): what a client sends to a mail
server to say who it is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.types import either  #6 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import MD5  #7 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #8 (line in Coconut source)
from prelude.Data.ByteString.Base64 import decode  #9 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode  #9 (line in Coconut source)

#: type UserName = String
if TYPE_CHECKING:  #12 (line in Coconut source)
    UserName = _coconut.TypeAliasType("UserName", 'str')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    UserName = _coconut_type_alias('UserName', 'str', _coconut.globals())  #12 (line in Coconut source)

#: type Password = String
if TYPE_CHECKING:  #14 (line in Coconut source)
    Password = _coconut.TypeAliasType("Password", 'str')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Password = _coconut_type_alias('Password', 'str', _coconut.globals())  #14 (line in Coconut source)

#: type Token = String
if TYPE_CHECKING:  #16 (line in Coconut source)
    Token = _coconut.TypeAliasType("Token", 'str')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Token = _coconut_type_alias('Token', 'str', _coconut.globals())  #16 (line in Coconut source)



class _coconut_union_AuthType(_coconut.union_base):  #19 (line in Coconut source)
    """
    data AuthType = PLAIN | LOGIN | LOGIN_OAUTH | CRAM_MD5
    -- shown as the protocol calls them
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PLAIN], _coconut.typing.Type[LOGIN], _coconut.typing.Type[LOGIN_OAUTH], _coconut.typing.Type[CRAM_MD5]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AuthType]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('PLAIN', 'LOGIN', 'LOGIN_OAUTH', 'CRAM_MD5')  #19 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __repr__(self: AuthType) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)
        return _coconut_tail_call_of(authName)(self)  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AuthType = _coconut.class_named(_coconut_py_str('AuthType'))(_coconut_union_AuthType)  #19 (line in Coconut source)
class PLAIN(_coconut_union_AuthType, _coconut.collections.namedtuple("PLAIN", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class LOGIN(_coconut_union_AuthType, _coconut.collections.namedtuple("LOGIN", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class LOGIN_OAUTH(_coconut_union_AuthType, _coconut.collections.namedtuple("LOGIN_OAUTH", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class CRAM_MD5(_coconut_union_AuthType, _coconut.collections.namedtuple("CRAM_MD5", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    AuthType: _coconut.typing.TypeAlias = PLAIN | LOGIN | LOGIN_OAUTH | CRAM_MD5  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_AuthType.__union_variants__ = (PLAIN, LOGIN, LOGIN_OAUTH, CRAM_MD5)  #19 (line in Coconut source)
    _coconut_union_AuthType.__union__ = _coconut_union_AuthType  #19 (line in Coconut source)
    AuthType = _coconut_union_AuthType  #19 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    def authName(kind: AuthType) -> str:  #32 (line in Coconut source)
        """What the protocol calls a way to log in."""  #32 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
            if _coconut.isinstance(kind, PLAIN) or _coconut.isinstance(kind, LOGIN) or _coconut.isinstance(kind, LOGIN_OAUTH) or _coconut.isinstance(kind, CRAM_MD5):  #32 (line in Coconut source)
                pass  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #32 (line in Coconut source)
        if _coconut.isinstance(kind, PLAIN):  #35 (line in Coconut source)
            return "PLAIN"  #35 (line in Coconut source)
        if _coconut.isinstance(kind, LOGIN):  #36 (line in Coconut source)
            return "LOGIN"  #36 (line in Coconut source)
        if _coconut.isinstance(kind, LOGIN_OAUTH):  #37 (line in Coconut source)
            return "XOAUTH2"  #37 (line in Coconut source)
        if _coconut.isinstance(kind, CRAM_MD5):  #38 (line in Coconut source)
            return "CRAM-MD5"  #38 (line in Coconut source)


        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'AuthType', "return": 'str'})  #32 (line in Coconut source)
    def authName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """What the protocol calls a way to log in."""  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PLAIN):  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PLAIN and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, PLAIN, 'PLAIN', 0)  #35 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)

                return "PLAIN"  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LOGIN):  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is LOGIN and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, LOGIN, 'LOGIN', 0)  #36 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)

                return "LOGIN"  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LOGIN_OAUTH):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is LOGIN_OAUTH and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, LOGIN_OAUTH, 'LOGIN_OAUTH', 0)  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)

                return "XOAUTH2"  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CRAM_MD5):  #38 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is CRAM_MD5 and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, CRAM_MD5, 'CRAM_MD5', 0)  #38 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)

                return "CRAM-MD5"  #38 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def authName', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




def encodeLogin(user: UserName, password: Password) -> (_coconut.typing.Tuple[bytes, bytes]):  #41 (line in Coconut source)
    """
    encodeLogin :: UserName -> Password -> (ByteString, ByteString)
    """  #44 (line in Coconut source)
    return (encode(user.encode()), encode(password.encode()))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeLogin)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def encodeLoginOAuth(user: UserName, token: Token) -> bytes:  #48 (line in Coconut source)
    """
    encodeLoginOAuth :: UserName -> Token -> ByteString
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(encode)(f"user={user}\x01auth=Bearer {token}\x01\x01".encode())  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeLoginOAuth)  #48 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def auth(kind: AuthType, challenge: str, user: UserName, password: Password) -> bytes:  #55 (line in Coconut source)
        """
    auth :: AuthType -> String -> UserName -> Password -> ByteString
    -- the answer to a server's challenge, which only CRAM_MD5 uses. (It
    --  comes in base64, which Haskell's forgets.)
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(kind, PLAIN) or _coconut.isinstance(kind, LOGIN) or _coconut.isinstance(kind, LOGIN_OAUTH) or _coconut.isinstance(kind, CRAM_MD5):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #55 (line in Coconut source)
        if _coconut.isinstance(kind, PLAIN):  #62 (line in Coconut source)
            return encode(f"{user}\0{user}\0{password}".encode())  #62 (line in Coconut source)
        if _coconut.isinstance(kind, LOGIN):  #63 (line in Coconut source)
            return b" ".join(encodeLogin(user, password))  #63 (line in Coconut source)
        if _coconut.isinstance(kind, LOGIN_OAUTH):  #64 (line in Coconut source)
            token = password  #64 (line in Coconut source)
            return encodeLoginOAuth(user, token)  #64 (line in Coconut source)
        if _coconut.isinstance(kind, CRAM_MD5):  #65 (line in Coconut source)
            _coconut_where_sent_0 = challenge.strip().encode()  #68 (line in Coconut source)
            _coconut_where_asked_0 = either(const(_coconut_where_sent_0), ident, decode(_coconut_where_sent_0))  #69 (line in Coconut source)


            return encode(  #65 (line in Coconut source)
                f"{user} {hmac(MD5(), password.encode(), _coconut_where_asked_0).hmacGetDigest}".encode())  #66 (line in Coconut source)

        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 kind, challenge, user, password', {"kind": 'AuthType', "challenge": 'str', "user": 'UserName', "password": 'Password', "return": 'bytes'})  #55 (line in Coconut source)
    def auth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    auth :: AuthType -> String -> UserName -> Password -> ByteString
    -- the answer to a server's challenge, which only CRAM_MD5 uses. (It
    --  comes in base64, which Haskell's forgets.)
    """  #55 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("user" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("password" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("user")  #62 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("password")  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PLAIN):  #62 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is PLAIN and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, PLAIN, 'PLAIN', 0)  #62 (line in Coconut source)
                    _coconut_match_set_name_user = _coconut_match_temp_9  #62 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_10  #62 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                user = _coconut_match_set_name_user  #62 (line in Coconut source)
                password = _coconut_match_set_name_password  #62 (line in Coconut source)

                return _coconut_tail_call_of(encode)(f"{user}\0{user}\0{password}".encode())  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("user" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("password" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("user")  #63 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("password")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, LOGIN):  #63 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is LOGIN and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, LOGIN, 'LOGIN', 0)  #63 (line in Coconut source)
                    _coconut_match_set_name_user = _coconut_match_temp_13  #63 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_14  #63 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                user = _coconut_match_set_name_user  #63 (line in Coconut source)
                password = _coconut_match_set_name_password  #63 (line in Coconut source)

                return b" ".join(encodeLogin(user, password))  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("user" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("token" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("user")  #64 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("token")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, LOGIN_OAUTH):  #64 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is LOGIN_OAUTH and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, LOGIN_OAUTH, 'LOGIN_OAUTH', 0)  #64 (line in Coconut source)
                    _coconut_match_set_name_user = _coconut_match_temp_17  #64 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_18  #64 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                user = _coconut_match_set_name_user  #64 (line in Coconut source)
                token = _coconut_match_set_name_token  #64 (line in Coconut source)

                return _coconut_tail_call_of(encodeLoginOAuth)(user, token)  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("challenge" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("user" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("password" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("challenge")  #65 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("user")  #65 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("password")  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, CRAM_MD5):  #65 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is CRAM_MD5 and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, CRAM_MD5, 'CRAM_MD5', 0)  #65 (line in Coconut source)
                    _coconut_match_set_name_challenge = _coconut_match_temp_21  #65 (line in Coconut source)
                    _coconut_match_set_name_user = _coconut_match_temp_22  #65 (line in Coconut source)
                    _coconut_match_set_name_password = _coconut_match_temp_23  #65 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                challenge = _coconut_match_set_name_challenge  #65 (line in Coconut source)
                user = _coconut_match_set_name_user  #65 (line in Coconut source)
                password = _coconut_match_set_name_password  #65 (line in Coconut source)

                _coconut_where_sent_0 = challenge.strip().encode()  #68 (line in Coconut source)
                _coconut_where_asked_0 = either(const(_coconut_where_sent_0), ident, decode(_coconut_where_sent_0))  #69 (line in Coconut source)


                return _coconut_tail_call_of(encode)(  #65 (line in Coconut source)
                    f"{user} {hmac(MD5(), password.encode(), _coconut_where_asked_0).hmacGetDigest}".encode())  #66 (line in Coconut source)


        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def auth', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




__all__ = [  #72 (line in Coconut source)
    "UserName",  #73 (line in Coconut source)
    "Password",  #74 (line in Coconut source)
    "Token",  #75 (line in Coconut source)
    "AuthType",  #76 (line in Coconut source)
    "PLAIN",  #77 (line in Coconut source)
    "LOGIN",  #78 (line in Coconut source)
    "LOGIN_OAUTH",  #79 (line in Coconut source)
    "CRAM_MD5",  #80 (line in Coconut source)
    "authName",  #81 (line in Coconut source)
    "encodeLogin",  #82 (line in Coconut source)
    "encodeLoginOAuth",  #83 (line in Coconut source)
    "auth"]  #84 (line in Coconut source)
