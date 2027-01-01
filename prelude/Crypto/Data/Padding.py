#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91cd8152

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Crypto/Data/Padding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Data.Padding (the crypton package): making data as long as some number of
blocks, and getting it back.

    pad(PKCS7(16), b"hello") == b"hello" + b"\\x0b" * 11
    unpad(PKCS7(16), pad(PKCS7(16), b"hello")) == Just(b"hello")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #10 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #10 (line in Coconut source)
from prelude.Data.ByteArray import convert  #10 (line in Coconut source)


class _coconut_union_Format(_coconut.union_base):  #13 (line in Coconut source)
    """
    data Format = PKCS5 | PKCS7 Int | ZERO Int
    -- bytes that say how many there are (up to a size of 8 for PKCS5), or zeros
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PKCS5], _coconut.typing.Type[PKCS7], _coconut.typing.Type[ZERO]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('PKCS5', 'PKCS7', 'ZERO')  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Format = _coconut.class_named(_coconut_py_str('Format'))(_coconut_union_Format)  #13 (line in Coconut source)
class PKCS5(_coconut_union_Format, _coconut.collections.namedtuple("PKCS5", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class PKCS7(_coconut_union_Format, _coconut.NamedTuple("PKCS7", [("size", 'int')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('size',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        size: int  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #19 (line in Coconut source)
class ZERO(_coconut_union_Format, _coconut.NamedTuple("ZERO", [("size", 'int')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('size',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        size: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #20 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    Format: _coconut.typing.TypeAlias = PKCS5 | PKCS7 | ZERO  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (PKCS5, PKCS7, ZERO)  #13 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #13 (line in Coconut source)
    Format = _coconut_union_Format  #13 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def pad(fmt: Format, b: ByteArrayAccess) -> bytes:  #23 (line in Coconut source)
    """
    pad :: ByteArray byteArray => Format -> byteArray -> byteArray
    -- with PKCS7, there's always some padding
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(_pad)(fmt, convert(b))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #23 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def _pad(fmt: Format, b: bytes) -> bytes:  #31 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #31 (line in Coconut source)
            if _coconut.isinstance(fmt, PKCS5) or _coconut.isinstance(fmt, PKCS7) or _coconut.isinstance(fmt, ZERO):  #31 (line in Coconut source)
                pass  #31 (line in Coconut source)
            else:  #31 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #31 (line in Coconut source)
        if _coconut.isinstance(fmt, PKCS5):  #33 (line in Coconut source)
            return _pad(PKCS7(8), b)  #33 (line in Coconut source)
        if _coconut.isinstance(fmt, PKCS7):  #34 (line in Coconut source)
            _coconut_case_size_0 = fmt.size  #34 (line in Coconut source)
            if 1 <= _coconut_case_size_0 <= 255:  #34 (line in Coconut source)
                _coconut_where_n_0 = _coconut_case_size_0 - len(b) % _coconut_case_size_0  #35 (line in Coconut source)
                return b + bytes([_coconut_where_n_0,]) * _coconut_where_n_0  #34 (line in Coconut source)

        if _coconut.isinstance(fmt, ZERO) and _coconut.bool():  #36 (line in Coconut source)
            _coconut_case_size_1 = fmt.size  #36 (line in Coconut source)
            if 1 <= _coconut_case_size_1:  #36 (line in Coconut source)
                return b"\0" * _coconut_case_size_1  #36 (line in Coconut source)
        if _coconut.isinstance(fmt, ZERO):  #37 (line in Coconut source)
            _coconut_case_size_2 = fmt.size  #37 (line in Coconut source)
            if 1 <= _coconut_case_size_2:  #37 (line in Coconut source)
                return b + b"\0" * (-len(b) % _coconut_case_size_2)  #37 (line in Coconut source)
        if _coconut.isinstance(fmt, PKCS7):  #38 (line in Coconut source)
            _coconut_case_size_3 = fmt.size  #38 (line in Coconut source)
            return error(  #38 (line in Coconut source)
                f"Crypto.Data.Padding: PKCS7 block size {_coconut_case_size_3} is not between 1 and 255")  #39 (line in Coconut source)
        if _coconut.isinstance(fmt, ZERO):  #41 (line in Coconut source)
            _coconut_case_size_4 = fmt.size  #41 (line in Coconut source)
            return error(  #41 (line in Coconut source)
                f"Crypto.Data.Padding: ZERO block size {_coconut_case_size_4} is not at least 1")  #42 (line in Coconut source)


        raise _coconut.NotImplementedError  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('1 fmt, b', {"fmt": 'Format', "b": 'bytes', "return": 'bytes'})  #31 (line in Coconut source)
    def _pad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #31 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #31 (line in Coconut source)
        while True:  #31 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, PKCS5):  #33 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PKCS5 and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, PKCS5, 'PKCS5', 0)  #33 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1  #33 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    b = _coconut_match_set_name_b  #33 (line in Coconut source)

                    try:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = _pad is _coconut_recursive_func_0  #33 (line in Coconut source)
                    except _coconut.NameError:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = False  #33 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #33 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(PKCS7(8), b)  #33 (line in Coconut source)
                        continue  #33 (line in Coconut source)
                    else:  #33 (line in Coconut source)
                        return _coconut_tail_call_of(_pad)(PKCS7(8), b)  #33 (line in Coconut source)


            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, PKCS7):  #34 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PKCS7 and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, PKCS7, 'PKCS7', 1)  #34 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4  #34 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_5[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    size = _coconut_match_set_name_size  #34 (line in Coconut source)
                    b = _coconut_match_set_name_b  #34 (line in Coconut source)
                    if 1 <= size <= 255:  #34 (line in Coconut source)

                        _coconut_where_n_0 = size - len(b) % size  #35 (line in Coconut source)
                        return b + bytes([_coconut_where_n_0,]) * _coconut_where_n_0  #34 (line in Coconut source)

                    else:  #34 (line in Coconut source)
                        _coconut_match_check_0 = False  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                    if _coconut_match_args[1] == b"":  #36 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #36 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, ZERO):  #36 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ZERO and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ZERO, 'ZERO', 1)  #36 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #36 (line in Coconut source)
                                _coconut_match_set_name_size = _coconut_match_temp_7[0]  #36 (line in Coconut source)
                                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                    _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    size = _coconut_match_set_name_size  #36 (line in Coconut source)
                    if 1 <= size:  #36 (line in Coconut source)

                        return b"\0" * size  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        _coconut_match_check_0 = False  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ZERO):  #37 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ZERO and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ZERO, 'ZERO', 1)  #37 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9  #37 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_10[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    size = _coconut_match_set_name_size  #37 (line in Coconut source)
                    b = _coconut_match_set_name_b  #37 (line in Coconut source)
                    if 1 <= size:  #37 (line in Coconut source)

                        return b + b"\0" * (-len(b) % size)  #37 (line in Coconut source)
                    else:  #37 (line in Coconut source)
                        _coconut_match_check_0 = False  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, PKCS7):  #38 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is PKCS7 and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, PKCS7, 'PKCS7', 1)  #38 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_12[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    size = _coconut_match_set_name_size  #38 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #38 (line in Coconut source)
                        f"Crypto.Data.Padding: PKCS7 block size {size} is not between 1 and 255")  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, ZERO):  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is ZERO and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, ZERO, 'ZERO', 1)  #41 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_14[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    size = _coconut_match_set_name_size  #41 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #41 (line in Coconut source)
                        f"Crypto.Data.Padding: ZERO block size {size} is not at least 1")  #42 (line in Coconut source)



            if _coconut_match_check_0 is False:  #31 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pad', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
            return None  #31 (line in Coconut source)

    _coconut_recursive_func_0 = _pad  #31 (line in Coconut source)



@_coconut_tco  #46 (line in Coconut source)
def unpad(fmt: Format, b: ByteArrayAccess) -> Maybe[bytes]:  #46 (line in Coconut source)
    """
    unpad :: ByteArray byteArray => Format -> byteArray -> Maybe byteArray
    -- zeros can't be told from data that ends in them, so there's no way to take
    --  those away
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_unpad)(fmt, convert(b))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpad)  #46 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _unpad(fmt: Format, b: bytes) -> Maybe[bytes]:  #55 (line in Coconut source)

        if _coconut.isinstance(fmt, PKCS5):  #57 (line in Coconut source)
            return _unpad(PKCS7(8), b)  #57 (line in Coconut source)
        _coconut_case_item_0 = fmt  #58 (line in Coconut source)
        if _coconut.bool():  #58 (line in Coconut source)
            _coconut_case_size_5 = _coconut_sentinel  #58 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_0, PKCS7) or _coconut.isinstance(_coconut_case_item_0, ZERO))  #58 (line in Coconut source)
            if _coconut_case_size_5 < 1 or not b or len(b) % _coconut_case_size_5 != 0:  #58 (line in Coconut source)
                return (nothing)  #59 (line in Coconut source)
        if _coconut.isinstance(fmt, PKCS7):  #61 (line in Coconut source)
            _coconut_case_size_6 = fmt.size  #61 (line in Coconut source)
            if _coconut_case_size_6 <= 255 and 1 <= b[-1] <= _coconut_case_size_6:  #61 (line in Coconut source)
                return (Just(b[:-b[-1]]) if constEq(b[-b[-1]:], b[-1:] * b[-1]) else nothing)  #62 (line in Coconut source)
        if _coconut.isinstance(fmt, ZERO):  #64 (line in Coconut source)
            if b[-1] != 0:  #64 (line in Coconut source)
                return Just(b)  #64 (line in Coconut source)
        return nothing  #65 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('1 fmt, b', {"fmt": 'Format', "b": 'bytes', "return": 'Maybe[bytes]'})  #55 (line in Coconut source)
    def _unpad(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #55 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #55 (line in Coconut source)
        while True:  #55 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
            if not _coconut_match_check_1:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, PKCS5):  #57 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is PKCS5 and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, PKCS5, 'PKCS5', 0)  #57 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_16  #57 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    b = _coconut_match_set_name_b  #57 (line in Coconut source)

                    try:  #57 (line in Coconut source)
                        _coconut_tre_check_0 = _unpad is _coconut_recursive_func_1  #57 (line in Coconut source)
                    except _coconut.NameError:  #57 (line in Coconut source)
                        _coconut_tre_check_0 = False  #57 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #57 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(PKCS7(8), b)  #57 (line in Coconut source)
                        continue  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        return _coconut_tail_call_of(_unpad)(PKCS7(8), b)  #57 (line in Coconut source)


            if not _coconut_match_check_1:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #58 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_19  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_1 = True  #58 (line in Coconut source)
                if _coconut_match_check_1:  #58 (line in Coconut source)
                    _coconut_match_check_1 = False  #58 (line in Coconut source)
                    if not _coconut_match_check_1:  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, PKCS7):  #58 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is PKCS7 and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, PKCS7, 'PKCS7', 1)  #58 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_size = _coconut_match_temp_20[0]  #58 (line in Coconut source)
                                _coconut_match_check_1 = True  #58 (line in Coconut source)
                        if _coconut_match_check_1:  #58 (line in Coconut source)
                            size = _coconut_match_set_name_size  #58 (line in Coconut source)

                    if not _coconut_match_check_1:  #58 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_18  #58 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, ZERO):  #58 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is ZERO and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, ZERO, 'ZERO', 1)  #58 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #58 (line in Coconut source)
                                _coconut_match_set_name_size = _coconut_match_temp_22[0]  #58 (line in Coconut source)
                                _coconut_match_check_1 = True  #58 (line in Coconut source)
                        if _coconut_match_check_1:  #58 (line in Coconut source)
                            size = _coconut_match_set_name_size  #58 (line in Coconut source)

                if _coconut_match_check_1:  #58 (line in Coconut source)
                    b = _coconut_match_set_name_b  #58 (line in Coconut source)
                    if size < 1 or not b or len(b) % size != 0:  #58 (line in Coconut source)

                        return (nothing)  #59 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        _coconut_match_check_1 = False  #58 (line in Coconut source)

            if not _coconut_match_check_1:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #61 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, PKCS7):  #61 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is PKCS7 and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, PKCS7, 'PKCS7', 1)  #61 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_24  #61 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_25[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)
                    size = _coconut_match_set_name_size  #61 (line in Coconut source)
                    b = _coconut_match_set_name_b  #61 (line in Coconut source)
                    if size <= 255 and 1 <= b[-1] <= size:  #61 (line in Coconut source)

                        if constEq(b[-b[-1]:], b[-1:] * b[-1]):  #62 (line in Coconut source)
                            return _coconut_tail_call_of(Just)(b[:-b[-1]])  #62 (line in Coconut source)
                        return nothing  #62 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        _coconut_match_check_1 = False  #61 (line in Coconut source)

            if not _coconut_match_check_1:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #64 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, ZERO):  #64 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ZERO and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ZERO, 'ZERO', 1)  #64 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_27  #64 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_1 = True  #64 (line in Coconut source)
                if _coconut_match_check_1:  #64 (line in Coconut source)
                    b = _coconut_match_set_name_b  #64 (line in Coconut source)
                    if b[-1] != 0:  #64 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(b)  #64 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        _coconut_match_check_1 = False  #64 (line in Coconut source)

            if not _coconut_match_check_1:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
                if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_1 = True  #65 (line in Coconut source)
                if _coconut_match_check_1:  #65 (line in Coconut source)

                    return nothing  #65 (line in Coconut source)



            if _coconut_match_check_1 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _unpad', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            return None  #55 (line in Coconut source)

    _coconut_recursive_func_1 = _unpad  #55 (line in Coconut source)



__all__ = [  #68 (line in Coconut source)
    "Format",  #69 (line in Coconut source)
    "PKCS5",  #70 (line in Coconut source)
    "PKCS7",  #71 (line in Coconut source)
    "ZERO",  #72 (line in Coconut source)
    "pad",  #73 (line in Coconut source)
    "unpad"]  #74 (line in Coconut source)
