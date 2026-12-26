#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe20e0700

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Crypto/OTP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.OTP (the crypton package): one-time passwords, as authenticator apps
show them.

    now = await getPOSIXTime
    ok = totpVerify(defaultTOTPParams, key, int(now), 123456)
"""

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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.deriving import Bounded  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.deriving import Enum  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #13 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #13 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #14 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #15 (line in Coconut source)
from prelude.Data.ByteArray import convert  #15 (line in Coconut source)

#: type OTP = Word32
if TYPE_CHECKING:  #18 (line in Coconut source)
    OTP = _coconut.TypeAliasType("OTP", 'int')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    OTP = _coconut_type_alias('OTP', 'int', _coconut.globals())  #18 (line in Coconut source)


#: type OTPTime = Word64
if TYPE_CHECKING:  #21 (line in Coconut source)
    OTPTime = _coconut.TypeAliasType("OTPTime", 'int')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    OTPTime = _coconut_type_alias('OTPTime', 'int', _coconut.globals())  #21 (line in Coconut source)



class _coconut_union_OTPDigits(_coconut.union_base):  #24 (line in Coconut source)
    """
    data OTPDigits = OTP4 | OTP5 | OTP6 | OTP7 | OTP8 | OTP9
    -- how many digits a password has (it's a number, so ones at the start
    --  that are 0 are up to you to show)
    """  #29 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OTP4], _coconut.typing.Type[OTP5], _coconut.typing.Type[OTP6], _coconut.typing.Type[OTP7], _coconut.typing.Type[OTP8], _coconut.typing.Type[OTP9]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OTPDigits]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('OTP4', 'OTP5', 'OTP6', 'OTP7', 'OTP8', 'OTP9')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OTPDigits = _coconut.class_named(_coconut_py_str('OTPDigits'))(_coconut_union_OTPDigits)  #24 (line in Coconut source)
class OTP4(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP4", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class OTP5(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP5", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class OTP6(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP6", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class OTP7(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP7", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class OTP8(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP8", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class OTP9(_coconut_union_OTPDigits, _coconut.collections.namedtuple("OTP9", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    OTPDigits = OTP4 | OTP5 | OTP6 | OTP7 | OTP8 | OTP9  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_OTPDigits.__union_variants__ = (OTP4, OTP5, OTP6, OTP7, OTP8, OTP9)  #24 (line in Coconut source)
    _coconut_union_OTPDigits.__union__ = _coconut_union_OTPDigits  #24 (line in Coconut source)
    OTPDigits = _coconut_union_OTPDigits  #24 (line in Coconut source)

@deriving(Enum, Bounded)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ClockSkew'))  #39 (line in Coconut source)
class _coconut_union_ClockSkew(_coconut.union_base):  #39 (line in Coconut source)
    """
    data ClockSkew = NoSkew | OneStep | TwoSteps | ThreeSteps | FourSteps
    -- how many time steps to accept a password before and after its time
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoSkew], _coconut.typing.Type[OneStep], _coconut.typing.Type[TwoSteps], _coconut.typing.Type[ThreeSteps], _coconut.typing.Type[FourSteps]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClockSkew]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('NoSkew', 'OneStep', 'TwoSteps', 'ThreeSteps', 'FourSteps')  #39 (line in Coconut source)
class NoSkew(_coconut_union_ClockSkew, _coconut.collections.namedtuple("NoSkew", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class OneStep(_coconut_union_ClockSkew, _coconut.collections.namedtuple("OneStep", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class TwoSteps(_coconut_union_ClockSkew, _coconut.collections.namedtuple("TwoSteps", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class ThreeSteps(_coconut_union_ClockSkew, _coconut.collections.namedtuple("ThreeSteps", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class FourSteps(_coconut_union_ClockSkew, _coconut.collections.namedtuple("FourSteps", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    ClockSkew = NoSkew | OneStep | TwoSteps | ThreeSteps | FourSteps  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_ClockSkew.__union_variants__ = (NoSkew, OneStep, TwoSteps, ThreeSteps, FourSteps)  #39 (line in Coconut source)
    _coconut_union_ClockSkew.__union__ = _coconut_union_ClockSkew  #39 (line in Coconut source)
    ClockSkew = _coconut_union_ClockSkew  #39 (line in Coconut source)

_digits: T.Dict[T.Any, int] = {OTP4: 4, OTP5: 5, OTP6: 6, OTP7: 7, OTP8: 8, OTP9: 9}  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
_steps: T.Dict[T.Any, int] = {  #52 (line in Coconut source)
    NoSkew: 0, OneStep: 1, TwoSteps: 2, ThreeSteps: 3, FourSteps: 4}  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


class TOTPParams(_coconut.NamedTuple("TOTPParams", [("algorithm", 'HashAlgorithm'), ("start", 'OTPTime'), ("step", 'int'), ("digits", 'OTPDigits'), ("skew", 'ClockSkew')])):  #57 (line in Coconut source)
    """
    data TOTPParams h
    -- see mkTOTPParams
    """  #67 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('algorithm', 'start', 'step', 'digits', 'skew')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        algorithm: HashAlgorithm  #57 (line in Coconut source)
        start: OTPTime  #57 (line in Coconut source)
        step: int  #57 (line in Coconut source)
        digits: OTPDigits  #57 (line in Coconut source)
        skew: ClockSkew  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithm, start, step, digits, skew,) = _coconut.data_field_getters(5)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithm', 'start', 'step', 'digits', 'skew'))  #57 (line in Coconut source)

def hotp(  #70 (line in Coconut source)
    alg: HashAlgorithm,  #71 (line in Coconut source)
    digits: OTPDigits,  #72 (line in Coconut source)
    key: ByteArrayAccess,  #73 (line in Coconut source)
    counter: int  #74 (line in Coconut source)
    ) -> OTP:  #75 (line in Coconut source)
    """
    hotp :: (HashAlgorithm hash, ByteArrayAccess key) => hash -> OTPDigits -> key -> Word64 -> OTP
    -- the password for a counter, that both sides have to keep
    """  #79 (line in Coconut source)
    _coconut_where_code_0 = convert(hmac(alg, key, (counter % 2**64).to_bytes(8, "big")))  #81 (line in Coconut source)
    _coconut_where_at_0 = _coconut_where_code_0[-1] & 0xf  #82 (line in Coconut source)
    _coconut_where_number_0 = int.from_bytes(_coconut_where_code_0[_coconut_where_at_0:_coconut_where_at_0 + 4], "big") & 0x7fffffff  #83 (line in Coconut source)


    return _coconut_where_number_0 % 10**_digits[type(digits)]  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hotp)  #70 (line in Coconut source)


def resynchronize(  #86 (line in Coconut source)
    alg: HashAlgorithm,  #87 (line in Coconut source)
    digits: OTPDigits,  #88 (line in Coconut source)
    window: int,  #89 (line in Coconut source)
    key: ByteArrayAccess,  #90 (line in Coconut source)
    counter: int,  #91 (line in Coconut source)
    passwords: (_coconut.typing.Tuple[OTP, _coconut.typing.Sequence[OTP]])  #92 (line in Coconut source)
    ) -> Maybe[int]:  #93 (line in Coconut source)
    """
    resynchronize :: (HashAlgorithm hash, ByteArrayAccess key) => hash -> OTPDigits -> Word16 -> key -> Word64 -> (OTP, [OTP]) -> Maybe Word64
    -- the counter after some passwords in a row, the first of which has one
    --  that's at most window after counter
    """  #98 (line in Coconut source)
    _coconut_where_at_1 = _coconut_partial(hotp, alg, digits, key)  #100 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_others_0 = passwords  #101 (line in Coconut source)
    _coconut_where_starts_0 = [i for i in range(counter, counter + window + 1) if _coconut_where_at_1(i) == _coconut_where_first_0][:1]  #102 (line in Coconut source)
    _coconut_where_ends_0 = [  #103 (line in Coconut source)
        i + 1 + len(_coconut_where_others_0)  #104 (line in Coconut source)
        for i in _coconut_where_starts_0 if  #105 (line in Coconut source)
        [_coconut_where_at_1(i + 1 + j) for j in range(len(_coconut_where_others_0))] == list(_coconut_where_others_0)]  #106 (line in Coconut source)
    _coconut_where_found_0 = Just(_coconut_where_ends_0[0]) if _coconut_where_ends_0 else nothing  #108 (line in Coconut source)


    return _coconut_where_found_0  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resynchronize)  #86 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def mkTOTPParams(alg: HashAlgorithm, start: OTPTime, step: int, digits: OTPDigits, skew: ClockSkew) -> Either[str, TOTPParams]:  #111 (line in Coconut source)
        """
    mkTOTPParams :: HashAlgorithm hash => hash -> OTPTime -> Word16 -> OTPDigits -> ClockSkew -> Either String (TOTPParams hash)
    -- a new password every step seconds (30 is usual), counting from start (0)
    """  #111 (line in Coconut source)

        if step <= 0:  #123 (line in Coconut source)
            return Left("Time step must be greater than zero")  #123 (line in Coconut source)
        if step > 300:  #124 (line in Coconut source)
            return Left(  #124 (line in Coconut source)
                "Time step cannot be greater than 300 seconds")  #125 (line in Coconut source)
        return Right(  #127 (line in Coconut source)
            TOTPParams(alg, start, step, digits, skew))  #128 (line in Coconut source)


#: defaultTOTPParams :: TOTPParams SHA1
#: (six digits, that change every 30 seconds, and are good for a minute more or less)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 alg, start, step, digits, skew', {"alg": 'HashAlgorithm', "start": 'OTPTime', "step": 'int', "digits": 'OTPDigits', "skew": 'ClockSkew', "return": 'Either[str, TOTPParams]'})  #111 (line in Coconut source)
    def mkTOTPParams(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """
    mkTOTPParams :: HashAlgorithm hash => hash -> OTPTime -> Word16 -> OTPDigits -> ClockSkew -> Either String (TOTPParams hash)
    -- a new password every step seconds (30 is usual), counting from start (0)
    """  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("step" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[2]  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                step = _coconut_match_set_name_step  #123 (line in Coconut source)
                if step <= 0:  #123 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Time step must be greater than zero")  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("step" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[2]  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                step = _coconut_match_set_name_step  #124 (line in Coconut source)
                if step > 300:  #124 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #124 (line in Coconut source)
                        "Time step cannot be greater than 300 seconds")  #125 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_0 = False  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("alg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("digits" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("skew" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("alg")  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("step")  #127 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("digits")  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("skew")  #127 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_temp_0  #127 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_1  #127 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_2  #127 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_3  #127 (line in Coconut source)
                _coconut_match_set_name_skew = _coconut_match_temp_4  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #127 (line in Coconut source)
                start = _coconut_match_set_name_start  #127 (line in Coconut source)
                step = _coconut_match_set_name_step  #127 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #127 (line in Coconut source)
                skew = _coconut_match_set_name_skew  #127 (line in Coconut source)

                return _coconut_tail_call_of(Right)(  #127 (line in Coconut source)
                    TOTPParams(alg, start, step, digits, skew))  #128 (line in Coconut source)





        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mkTOTPParams', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




defaultTOTPParams: TOTPParams = TOTPParams(SHA1(), 0, 30, OTP6(), TwoSteps())  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def totp(params: TOTPParams, key: ByteArrayAccess, now: OTPTime) -> OTP:  #137 (line in Coconut source)
    """
    totp :: (HashAlgorithm hash, ByteArrayAccess key) => TOTPParams hash -> key -> OTPTime -> OTP
    -- the password for a time, in seconds since 1970
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(hotp)(params.algorithm, params.digits, key, (now - params.start) // params.step)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totp)  #137 (line in Coconut source)


def totpVerify(  #145 (line in Coconut source)
    params: TOTPParams,  #146 (line in Coconut source)
    key: ByteArrayAccess,  #147 (line in Coconut source)
    now: OTPTime,  #148 (line in Coconut source)
    otp: OTP  #149 (line in Coconut source)
    ) -> bool:  #150 (line in Coconut source)
    """
    totpVerify :: (HashAlgorithm hash, ByteArrayAccess key) => TOTPParams hash -> key -> OTPTime -> OTP -> Bool
    """  #153 (line in Coconut source)
    _coconut_where_skew_0 = _steps[type(params.skew)]  #157 (line in Coconut source)


    return otp in [  #154 (line in Coconut source)
        totp(params, key, now + i * params.step) for i in range(-_coconut_where_skew_0, _coconut_where_skew_0 + 1)]  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(totpVerify)  #145 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "OTPDigits",  #161 (line in Coconut source)
    "ClockSkew",  #162 (line in Coconut source)
    "TOTPParams",  #163 (line in Coconut source)
    "hotp",  #164 (line in Coconut source)
    "resynchronize",  #165 (line in Coconut source)
    "mkTOTPParams",  #166 (line in Coconut source)
    "defaultTOTPParams",  #167 (line in Coconut source)
    "totp",  #168 (line in Coconut source)
    "totpVerify",  #169 (line in Coconut source)
    "OTP",  #170 (line in Coconut source)
    "OTPTime",  #171 (line in Coconut source)
    "OTP4",  #172 (line in Coconut source)
    "OTP5",  #173 (line in Coconut source)
    "OTP6",  #174 (line in Coconut source)
    "OTP7",  #175 (line in Coconut source)
    "OTP8",  #176 (line in Coconut source)
    "OTP9",  #177 (line in Coconut source)
    "NoSkew",  #178 (line in Coconut source)
    "OneStep",  #179 (line in Coconut source)
    "TwoSteps",  #180 (line in Coconut source)
    "ThreeSteps",  #181 (line in Coconut source)
    "FourSteps"]  #182 (line in Coconut source)
