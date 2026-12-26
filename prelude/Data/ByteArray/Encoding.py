#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf3e75a5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/ByteArray/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteArray.Encoding (the memory package): bytes as text, in base 16, 32,
or 64.

    convertToBase(Base16(), hashWith(SHA256(), b"hello"))
    convertFromBase(Base64(), b"!!!") == Left("base64: input: invalid length")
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



import base64  #9 (line in Coconut source)

from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #12 (line in Coconut source)
from prelude.Data.ByteArray import convert  #12 (line in Coconut source)


class _coconut_union_Base(_coconut.union_base):  #15 (line in Coconut source)
    """
    data Base = Base16 | Base32 | Base64 | Base64URLUnpadded | Base64OpenBSD
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Base16], _coconut.typing.Type[Base32], _coconut.typing.Type[Base64], _coconut.typing.Type[Base64URLUnpadded], _coconut.typing.Type[Base64OpenBSD]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Base]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Base16', 'Base32', 'Base64', 'Base64URLUnpadded', 'Base64OpenBSD')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Base = _coconut.class_named(_coconut_py_str('Base'))(_coconut_union_Base)  #15 (line in Coconut source)
class Base16(_coconut_union_Base, _coconut.collections.namedtuple("Base16", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class Base32(_coconut_union_Base, _coconut.collections.namedtuple("Base32", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class Base64(_coconut_union_Base, _coconut.collections.namedtuple("Base64", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class Base64URLUnpadded(_coconut_union_Base, _coconut.collections.namedtuple("Base64URLUnpadded", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Base64OpenBSD(_coconut_union_Base, _coconut.collections.namedtuple("Base64OpenBSD", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)



if TYPE_CHECKING:  #15 (line in Coconut source)
    Base = Base16 | Base32 | Base64 | Base64URLUnpadded | Base64OpenBSD  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Base.__union_variants__ = (Base16, Base32, Base64, Base64URLUnpadded, Base64OpenBSD)  #15 (line in Coconut source)
    _coconut_union_Base.__union__ = _coconut_union_Base  #15 (line in Coconut source)
    Base = _coconut_union_Base  #15 (line in Coconut source)

_upper = b"ABCDEFGHIJKLMNOPQRSTUVWXYZ"  #26 (line in Coconut source)
_standard = _upper + _upper.lower() + b"0123456789+/"  #27 (line in Coconut source)
_openbsd = b"./" + _standard[:-2]  #28 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def convertToBase(base: Base, b: ByteArrayAccess) -> bytes:  #31 (line in Coconut source)
        """
    convertToBase :: (ByteArrayAccess bin, ByteArray bout) => Base -> bin -> bout
    """  #31 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #31 (line in Coconut source)
            if _coconut.isinstance(base, Base16) or _coconut.isinstance(base, Base32) or _coconut.isinstance(base, Base64) or _coconut.isinstance(base, Base64URLUnpadded) or _coconut.isinstance(base, Base64OpenBSD):  #31 (line in Coconut source)
                pass  #31 (line in Coconut source)
            else:  #31 (line in Coconut source)
                _coconut.match_must_be_total(base)  #31 (line in Coconut source)
        if _coconut.isinstance(base, Base16):  #36 (line in Coconut source)
            return base64.b16encode(convert(b)).lower()  #36 (line in Coconut source)
        if _coconut.isinstance(base, Base32):  #37 (line in Coconut source)
            return base64.b32encode(convert(b))  #37 (line in Coconut source)
        if _coconut.isinstance(base, Base64):  #38 (line in Coconut source)
            return base64.b64encode(convert(b))  #38 (line in Coconut source)
        if _coconut.isinstance(base, Base64URLUnpadded):  #39 (line in Coconut source)
            return base64.urlsafe_b64encode(convert(b)).rstrip(b"=")  #39 (line in Coconut source)
        if _coconut.isinstance(base, Base64OpenBSD):  #40 (line in Coconut source)
            return (base64.b64encode(convert(b))  #41 (line in Coconut source)
                .rstrip(b"=")  #42 (line in Coconut source)
                .translate(bytes.maketrans(_standard, _openbsd)))  #43 (line in Coconut source)


        raise _coconut.NotImplementedError  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('1 base, b', {"base": 'Base', "b": 'ByteArrayAccess', "return": 'bytes'})  #31 (line in Coconut source)
    def convertToBase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        """
    convertToBase :: (ByteArrayAccess bin, ByteArray bout) => Base -> bin -> bout
    """  #31 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Base16):  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Base16 and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Base16, 'Base16', 0)  #36 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_1  #36 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                b = _coconut_match_set_name_b  #36 (line in Coconut source)

                return _coconut_tail_call_of(base64.b16encode(convert(b)).lower)()  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Base32):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Base32 and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Base32, 'Base32', 0)  #37 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                b = _coconut_match_set_name_b  #37 (line in Coconut source)

                return _coconut_tail_call_of(base64.b32encode)(convert(b))  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Base64):  #38 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Base64 and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Base64, 'Base64', 0)  #38 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_7  #38 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                b = _coconut_match_set_name_b  #38 (line in Coconut source)

                return _coconut_tail_call_of(base64.b64encode)(convert(b))  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Base64URLUnpadded):  #39 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Base64URLUnpadded and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Base64URLUnpadded, 'Base64URLUnpadded', 0)  #39 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_10  #39 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                b = _coconut_match_set_name_b  #39 (line in Coconut source)

                return _coconut_tail_call_of(base64.urlsafe_b64encode(convert(b)).rstrip)(b"=")  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Base64OpenBSD):  #40 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Base64OpenBSD and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Base64OpenBSD, 'Base64OpenBSD', 0)  #40 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_13  #40 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                b = _coconut_match_set_name_b  #40 (line in Coconut source)

                return _coconut_tail_call_of(base64.b64encode(convert(b))  #41 (line in Coconut source)
                    .rstrip(b"=")  #42 (line in Coconut source)
                    .translate)(bytes.maketrans(_standard, _openbsd))  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def convertToBase', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




@_coconut_tco  #47 (line in Coconut source)
def _decoded(  #47 (line in Coconut source)
    name: str,  #48 (line in Coconut source)
    digits: bytes,  #49 (line in Coconut source)
    is_length: _coconut.typing.Callable[[int], bool],  #50 (line in Coconut source)
    decode: _coconut.typing.Callable[[bytes], bytes],  #51 (line in Coconut source)
    b: bytes,  #52 (line in Coconut source)
    padding: int=0  #53 (line in Coconut source)
    ) -> Either[str, bytes]:  #54 (line in Coconut source)
    """Decodes b, the last of which is padding, if everything else in it is one of the digits."""  #55 (line in Coconut source)
    if not is_length(len(b)):  #56 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{name}: input: invalid length")  #57 (line in Coconut source)
    wrong = [i for i, x in enumerate(b[:len(b) - padding]) if x not in digits]  #58 (line in Coconut source)
    if wrong:  #61 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{name}: input: invalid encoding at offset: {wrong[0]}")  #60 (line in Coconut source)
    return _coconut_tail_call_of(Right)(decode(b))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #47 (line in Coconut source)


def _padding(most: int, b: bytes) -> int:  #66 (line in Coconut source)
    return min(most, len(b) - len(b.rstrip(b"=")))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padding)  #66 (line in Coconut source)


def _padded(b: bytes) -> bytes:  #69 (line in Coconut source)
    return b + b"=" * (-len(b) % 4)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #69 (line in Coconut source)


def _multiple(n: int) -> _coconut.typing.Callable[[int], bool]:  #72 (line in Coconut source)
    return lambda size: size % n == 0  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multiple)  #72 (line in Coconut source)


def _unpadded(size: int) -> bool:  #75 (line in Coconut source)
    return size % 4 != 1  #75 (line in Coconut source)


# (base32 can only have some amounts of padding, and this rounds them down to those)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpadded)  #75 (line in Coconut source)


_base32_padding = (0, 1, 1, 3, 4, 4, 6)  #79 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def convertFromBase(base: Base, b: ByteArrayAccess) -> Either[str, bytes]:  #82 (line in Coconut source)
        """
    convertFromBase :: (ByteArrayAccess bin, ByteArray bout) => Base -> bin -> Either String bout
    """  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(base, Base16) or _coconut.isinstance(base, Base32) or _coconut.isinstance(base, Base64) or _coconut.isinstance(base, Base64URLUnpadded) or _coconut.isinstance(base, Base64OpenBSD):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(base)  #82 (line in Coconut source)
        if _coconut.isinstance(base, Base16):  #87 (line in Coconut source)
            return _decoded(  #88 (line in Coconut source)
                "base16",  #89 (line in Coconut source)
                b"0123456789abcdefABCDEF",  #90 (line in Coconut source)
                _multiple(2),  #91 (line in Coconut source)
                _coconut_partial(base64.b16decode, casefold=True),  #92 (line in Coconut source)
                convert(b))  #93 (line in Coconut source)
        if _coconut.isinstance(base, Base32):  #95 (line in Coconut source)
            return _decoded(  #95 (line in Coconut source)
                "base32",  #96 (line in Coconut source)
                _upper + b"234567",  #97 (line in Coconut source)
                _multiple(8),  #98 (line in Coconut source)
                base64.b32decode,  #99 (line in Coconut source)
                convert(b),  #100 (line in Coconut source)
                _base32_padding[_padding(6, convert(b))])  #101 (line in Coconut source)
        if _coconut.isinstance(base, Base64):  #103 (line in Coconut source)
            return _decoded(  #104 (line in Coconut source)
                "base64",  #105 (line in Coconut source)
                _standard,  #106 (line in Coconut source)
                _multiple(4),  #107 (line in Coconut source)
                base64.b64decode,  #108 (line in Coconut source)
                convert(b),  #109 (line in Coconut source)
                _padding(2, convert(b)))  #110 (line in Coconut source)
        if _coconut.isinstance(base, Base64URLUnpadded):  #112 (line in Coconut source)
            return _decoded(  #112 (line in Coconut source)
                "base64URL unpadded",  #113 (line in Coconut source)
                _standard[:-2] + b"-_",  #114 (line in Coconut source)
                _unpadded,  #115 (line in Coconut source)
                _coconut_base_compose(_padded, (base64.urlsafe_b64decode, 0, False)),  #116 (line in Coconut source)
                convert(b))  #117 (line in Coconut source)
        if _coconut.isinstance(base, Base64OpenBSD):  #119 (line in Coconut source)
            return _decoded(  #119 (line in Coconut source)
                "base64 unpadded",  #120 (line in Coconut source)
                _openbsd,  #121 (line in Coconut source)
                _unpadded,  #122 (line in Coconut source)
                lambda x: base64.b64decode(  #123 (line in Coconut source)
                    _padded(x.translate(bytes.maketrans(_openbsd, _standard)))),  #124 (line in Coconut source)
                convert(b))  #126 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 base, b', {"base": 'Base', "b": 'ByteArrayAccess', "return": 'Either[str, bytes]'})  #82 (line in Coconut source)
    def convertFromBase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    convertFromBase :: (ByteArrayAccess bin, ByteArray bout) => Base -> bin -> Either String bout
    """  #82 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Base16):  #87 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Base16 and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Base16, 'Base16', 0)  #87 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_16  #87 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                b = _coconut_match_set_name_b  #87 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(  #88 (line in Coconut source)
                    "base16",  #89 (line in Coconut source)
                    b"0123456789abcdefABCDEF",  #90 (line in Coconut source)
                    _multiple(2),  #91 (line in Coconut source)
                    _coconut_partial(base64.b16decode, casefold=True),  #92 (line in Coconut source)
                    convert(b))  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Base32):  #95 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Base32 and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, Base32, 'Base32', 0)  #95 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_19  #95 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                b = _coconut_match_set_name_b  #95 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(  #95 (line in Coconut source)
                    "base32",  #96 (line in Coconut source)
                    _upper + b"234567",  #97 (line in Coconut source)
                    _multiple(8),  #98 (line in Coconut source)
                    base64.b32decode,  #99 (line in Coconut source)
                    convert(b),  #100 (line in Coconut source)
                    _base32_padding[_padding(6, convert(b))])  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Base64):  #103 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Base64 and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, Base64, 'Base64', 0)  #103 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_22  #103 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                b = _coconut_match_set_name_b  #103 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(  #104 (line in Coconut source)
                    "base64",  #105 (line in Coconut source)
                    _standard,  #106 (line in Coconut source)
                    _multiple(4),  #107 (line in Coconut source)
                    base64.b64decode,  #108 (line in Coconut source)
                    convert(b),  #109 (line in Coconut source)
                    _padding(2, convert(b)))  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Base64URLUnpadded):  #112 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Base64URLUnpadded and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Base64URLUnpadded, 'Base64URLUnpadded', 0)  #112 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_25  #112 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                b = _coconut_match_set_name_b  #112 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(  #112 (line in Coconut source)
                    "base64URL unpadded",  #113 (line in Coconut source)
                    _standard[:-2] + b"-_",  #114 (line in Coconut source)
                    _unpadded,  #115 (line in Coconut source)
                    _coconut_base_compose(_padded, (base64.urlsafe_b64decode, 0, False)),  #116 (line in Coconut source)
                    convert(b))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Base64OpenBSD):  #119 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Base64OpenBSD and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Base64OpenBSD, 'Base64OpenBSD', 0)  #119 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_28  #119 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                b = _coconut_match_set_name_b  #119 (line in Coconut source)

                return _coconut_tail_call_of(_decoded)(  #119 (line in Coconut source)
                    "base64 unpadded",  #120 (line in Coconut source)
                    _openbsd,  #121 (line in Coconut source)
                    _unpadded,  #122 (line in Coconut source)
                    lambda x: base64.b64decode(  #123 (line in Coconut source)
                        _padded(x.translate(bytes.maketrans(_openbsd, _standard)))),  #124 (line in Coconut source)
                    convert(b))  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def convertFromBase', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




__all__ = [  #130 (line in Coconut source)
    "Base",  #131 (line in Coconut source)
    "Base16",  #132 (line in Coconut source)
    "Base32",  #133 (line in Coconut source)
    "Base64",  #134 (line in Coconut source)
    "Base64URLUnpadded",  #135 (line in Coconut source)
    "Base64OpenBSD",  #136 (line in Coconut source)
    "convertToBase",  #137 (line in Coconut source)
    "convertFromBase"]  #138 (line in Coconut source)
