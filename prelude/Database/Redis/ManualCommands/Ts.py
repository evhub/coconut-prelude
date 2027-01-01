#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd61dc100

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/Ts.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.Ts: time series.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #8 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #8 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #9 (line in Coconut source)
from prelude.Database.Redis.Types import pair  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #10 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #10 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #10 (line in Coconut source)
from prelude.Database.Redis.Types import option  #10 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #10 (line in Coconut source)


class TsSample(_coconut.NamedTuple("TsSample", [("tsSampleTimestamp", 'int'), ("tsSampleValue", 'float')])):  #13 (line in Coconut source)
    """
    data TsSample = TsSample {..}
    """  #16 (line in Coconut source)


    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('tsSampleTimestamp', 'tsSampleValue')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        tsSampleTimestamp: int  #13 (line in Coconut source)
        tsSampleValue: float  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsSampleTimestamp, tsSampleValue,) = _coconut.data_field_getters(2)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsSampleTimestamp', 'tsSampleValue'))  #13 (line in Coconut source)

class _coconut_union_TsEncoding(_coconut.union_base):  #19 (line in Coconut source)
    """
    data TsEncoding = TsUncompressed | TsCompressed
    """  #22 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsUncompressed], _coconut.typing.Type[TsCompressed]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsEncoding]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('TsUncompressed', 'TsCompressed')  #19 (line in Coconut source)

    if TYPE_CHECKING:  #27 (line in Coconut source)
        def __encode__(self: TsEncoding) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
                if _coconut.isinstance(self, TsUncompressed) or _coconut.isinstance(self, TsCompressed):  #27 (line in Coconut source)
                    pass  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #27 (line in Coconut source)
            if _coconut.isinstance(self, TsUncompressed):  #29 (line in Coconut source)
                return b"UNCOMPRESSED"  #29 (line in Coconut source)
            if _coconut.isinstance(self, TsCompressed):  #30 (line in Coconut source)
                return b"COMPRESSED"  #30 (line in Coconut source)


            raise _coconut.NotImplementedError  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #27 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #27 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TsUncompressed):  #29 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TsUncompressed and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, TsUncompressed, 'TsUncompressed', 0)  #29 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)

                    return b"UNCOMPRESSED"  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, TsCompressed):  #30 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TsCompressed and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, TsCompressed, 'TsCompressed', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)

                    return b"COMPRESSED"  #30 (line in Coconut source)



            if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsEncoding = _coconut.class_named(_coconut_py_str('TsEncoding'))(_coconut_union_TsEncoding)  #19 (line in Coconut source)
class TsUncompressed(_coconut_union_TsEncoding, _coconut.collections.namedtuple("TsUncompressed", ()), _coconut.union_variant):  #23 (line in Coconut source)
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

class TsCompressed(_coconut_union_TsEncoding, _coconut.collections.namedtuple("TsCompressed", ()), _coconut.union_variant):  #24 (line in Coconut source)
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
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    TsEncoding: _coconut.typing.TypeAlias = TsUncompressed | TsCompressed  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_TsEncoding.__union_variants__ = (TsUncompressed, TsCompressed)  #19 (line in Coconut source)
    _coconut_union_TsEncoding.__union__ = _coconut_union_TsEncoding  #19 (line in Coconut source)
    TsEncoding = _coconut_union_TsEncoding  #19 (line in Coconut source)

class _coconut_union_TsDuplicatePolicy(_coconut.union_base):  #33 (line in Coconut source)
    """
    data TsDuplicatePolicy = TsDuplicateBlock | TsDuplicateFirst | TsDuplicateLast
        | TsDuplicateMin | TsDuplicateMax | TsDuplicateSum
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsDuplicateBlock], _coconut.typing.Type[TsDuplicateFirst], _coconut.typing.Type[TsDuplicateLast], _coconut.typing.Type[TsDuplicateMin], _coconut.typing.Type[TsDuplicateMax], _coconut.typing.Type[TsDuplicateSum]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsDuplicatePolicy]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('TsDuplicateBlock', 'TsDuplicateFirst', 'TsDuplicateLast', 'TsDuplicateMin', 'TsDuplicateMax', 'TsDuplicateSum')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __encode__(self: TsDuplicatePolicy) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #46 (line in Coconut source)
                if _coconut.isinstance(self, TsDuplicateBlock) or _coconut.isinstance(self, TsDuplicateFirst) or _coconut.isinstance(self, TsDuplicateLast) or _coconut.isinstance(self, TsDuplicateMin) or _coconut.isinstance(self, TsDuplicateMax) or _coconut.isinstance(self, TsDuplicateSum):  #46 (line in Coconut source)
                    pass  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #46 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateBlock):  #48 (line in Coconut source)
                return b"BLOCK"  #48 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateFirst):  #49 (line in Coconut source)
                return b"FIRST"  #49 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateLast):  #50 (line in Coconut source)
                return b"LAST"  #50 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateMin):  #51 (line in Coconut source)
                return b"MIN"  #51 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateMax):  #52 (line in Coconut source)
                return b"MAX"  #52 (line in Coconut source)
            if _coconut.isinstance(self, TsDuplicateSum):  #53 (line in Coconut source)
                return b"SUM"  #53 (line in Coconut source)


            raise _coconut.NotImplementedError  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            if not _coconut_match_check_1:  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, TsDuplicateBlock):  #48 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TsDuplicateBlock and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, TsDuplicateBlock, 'TsDuplicateBlock', 0)  #48 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)

                    return b"BLOCK"  #48 (line in Coconut source)

            if not _coconut_match_check_1:  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, TsDuplicateFirst):  #49 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is TsDuplicateFirst and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, TsDuplicateFirst, 'TsDuplicateFirst', 0)  #49 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)

                    return b"FIRST"  #49 (line in Coconut source)

            if not _coconut_match_check_1:  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, TsDuplicateLast):  #50 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TsDuplicateLast and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, TsDuplicateLast, 'TsDuplicateLast', 0)  #50 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_1 = True  #50 (line in Coconut source)
                if _coconut_match_check_1:  #50 (line in Coconut source)

                    return b"LAST"  #50 (line in Coconut source)

            if not _coconut_match_check_1:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, TsDuplicateMin):  #51 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is TsDuplicateMin and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, TsDuplicateMin, 'TsDuplicateMin', 0)  #51 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_1 = True  #51 (line in Coconut source)
                if _coconut_match_check_1:  #51 (line in Coconut source)

                    return b"MIN"  #51 (line in Coconut source)

            if not _coconut_match_check_1:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, TsDuplicateMax):  #52 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TsDuplicateMax and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, TsDuplicateMax, 'TsDuplicateMax', 0)  #52 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_1 = True  #52 (line in Coconut source)
                if _coconut_match_check_1:  #52 (line in Coconut source)

                    return b"MAX"  #52 (line in Coconut source)

            if not _coconut_match_check_1:  #53 (line in Coconut source)
                if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TsDuplicateSum):  #53 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TsDuplicateSum and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, TsDuplicateSum, 'TsDuplicateSum', 0)  #53 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_1 = True  #53 (line in Coconut source)
                if _coconut_match_check_1:  #53 (line in Coconut source)

                    return b"SUM"  #53 (line in Coconut source)



            if _coconut_match_check_1 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsDuplicatePolicy = _coconut.class_named(_coconut_py_str('TsDuplicatePolicy'))(_coconut_union_TsDuplicatePolicy)  #33 (line in Coconut source)
class TsDuplicateBlock(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateBlock", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class TsDuplicateFirst(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateFirst", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class TsDuplicateLast(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateLast", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class TsDuplicateMin(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateMin", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class TsDuplicateMax(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateMax", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class TsDuplicateSum(_coconut_union_TsDuplicatePolicy, _coconut.collections.namedtuple("TsDuplicateSum", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    TsDuplicatePolicy: _coconut.typing.TypeAlias = TsDuplicateBlock | TsDuplicateFirst | TsDuplicateLast | TsDuplicateMin | TsDuplicateMax | TsDuplicateSum  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_TsDuplicatePolicy.__union_variants__ = (TsDuplicateBlock, TsDuplicateFirst, TsDuplicateLast, TsDuplicateMin, TsDuplicateMax, TsDuplicateSum)  #33 (line in Coconut source)
    _coconut_union_TsDuplicatePolicy.__union__ = _coconut_union_TsDuplicatePolicy  #33 (line in Coconut source)
    TsDuplicatePolicy = _coconut_union_TsDuplicatePolicy  #33 (line in Coconut source)

class TsIgnore(_coconut.NamedTuple("TsIgnore", [("tsIgnoreMaxTimeDiff", 'int'), ("tsIgnoreMaxValDiff", 'float')])):  #56 (line in Coconut source)
    """
    data TsIgnore = TsIgnore {..}
    """  #59 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('tsIgnoreMaxTimeDiff', 'tsIgnoreMaxValDiff')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        tsIgnoreMaxTimeDiff: int  #56 (line in Coconut source)
        tsIgnoreMaxValDiff: float  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsIgnoreMaxTimeDiff, tsIgnoreMaxValDiff,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsIgnoreMaxTimeDiff', 'tsIgnoreMaxValDiff'))  #56 (line in Coconut source)

class TsCreateOpts(_coconut.NamedTuple("TsCreateOpts", [("tsCreateRetention", 'Maybe[int]'), ("tsCreateEncoding", 'Maybe[TsEncoding]'), ("tsCreateChunkSize", 'Maybe[int]'), ("tsCreateDuplicatePolicy", 'Maybe[TsDuplicatePolicy]'), ("tsCreateIgnore", 'Maybe[TsIgnore]'), ("tsCreateLabels", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]')])):  #62 (line in Coconut source)
    """
    data TsCreateOpts = TsCreateOpts {..}
    """  #72 (line in Coconut source)


    #: defaultTsCreateOpts :: TsCreateOpts
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('tsCreateRetention', 'tsCreateEncoding', 'tsCreateChunkSize', 'tsCreateDuplicatePolicy', 'tsCreateIgnore', 'tsCreateLabels')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        tsCreateRetention: Maybe[int]  #62 (line in Coconut source)
        tsCreateEncoding: Maybe[TsEncoding]  #62 (line in Coconut source)
        tsCreateChunkSize: Maybe[int]  #62 (line in Coconut source)
        tsCreateDuplicatePolicy: Maybe[TsDuplicatePolicy]  #62 (line in Coconut source)
        tsCreateIgnore: Maybe[TsIgnore]  #62 (line in Coconut source)
        tsCreateLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsCreateRetention, tsCreateEncoding, tsCreateChunkSize, tsCreateDuplicatePolicy, tsCreateIgnore, tsCreateLabels,) = _coconut.data_field_getters(6)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    def __new__(cls,  #62 (line in Coconut source)
        tsCreateRetention: Maybe[int]=nothing,  #63 (line in Coconut source)
        tsCreateEncoding: Maybe[TsEncoding]=nothing,  #64 (line in Coconut source)
        tsCreateChunkSize: Maybe[int]=nothing,  #65 (line in Coconut source)
        tsCreateDuplicatePolicy: Maybe[TsDuplicatePolicy]=nothing,  #66 (line in Coconut source)
        tsCreateIgnore: Maybe[TsIgnore]=nothing,  #67 (line in Coconut source)
        tsCreateLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[]):  #68 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsCreateRetention, tsCreateEncoding, tsCreateChunkSize, tsCreateDuplicatePolicy, tsCreateIgnore, tsCreateLabels))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #62 (line in Coconut source)
        _field_defaults = {"tsCreateRetention": __new__.__defaults__[0], "tsCreateEncoding": __new__.__defaults__[1], "tsCreateChunkSize": __new__.__defaults__[2], "tsCreateDuplicatePolicy": __new__.__defaults__[3], "tsCreateIgnore": __new__.__defaults__[4], "tsCreateLabels": __new__.__defaults__[5]}  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsCreateRetention', 'tsCreateEncoding', 'tsCreateChunkSize', 'tsCreateDuplicatePolicy', 'tsCreateIgnore', 'tsCreateLabels'))  #62 (line in Coconut source)

defaultTsCreateOpts: TsCreateOpts = TsCreateOpts()  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


class TsAlterOpts(_coconut.NamedTuple("TsAlterOpts", [("tsAlterRetention", 'Maybe[int]'), ("tsAlterChunkSize", 'Maybe[int]'), ("tsAlterDuplicatePolicy", 'Maybe[TsDuplicatePolicy]'), ("tsAlterLabels", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]')])):  #79 (line in Coconut source)
    """
    data TsAlterOpts = TsAlterOpts {..}
    """  #87 (line in Coconut source)


    #: defaultTsAlterOpts :: TsAlterOpts
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('tsAlterRetention', 'tsAlterChunkSize', 'tsAlterDuplicatePolicy', 'tsAlterLabels')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        tsAlterRetention: Maybe[int]  #79 (line in Coconut source)
        tsAlterChunkSize: Maybe[int]  #79 (line in Coconut source)
        tsAlterDuplicatePolicy: Maybe[TsDuplicatePolicy]  #79 (line in Coconut source)
        tsAlterLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsAlterRetention, tsAlterChunkSize, tsAlterDuplicatePolicy, tsAlterLabels,) = _coconut.data_field_getters(4)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    def __new__(cls,  #79 (line in Coconut source)
        tsAlterRetention: Maybe[int]=nothing,  #80 (line in Coconut source)
        tsAlterChunkSize: Maybe[int]=nothing,  #81 (line in Coconut source)
        tsAlterDuplicatePolicy: Maybe[TsDuplicatePolicy]=nothing,  #82 (line in Coconut source)
        tsAlterLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[]):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsAlterRetention, tsAlterChunkSize, tsAlterDuplicatePolicy, tsAlterLabels))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #79 (line in Coconut source)
        _field_defaults = {"tsAlterRetention": __new__.__defaults__[0], "tsAlterChunkSize": __new__.__defaults__[1], "tsAlterDuplicatePolicy": __new__.__defaults__[2], "tsAlterLabels": __new__.__defaults__[3]}  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsAlterRetention', 'tsAlterChunkSize', 'tsAlterDuplicatePolicy', 'tsAlterLabels'))  #79 (line in Coconut source)

defaultTsAlterOpts: TsAlterOpts = TsAlterOpts()  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


class TsAddOpts(_coconut.NamedTuple("TsAddOpts", [("tsAddRetention", 'Maybe[int]'), ("tsAddEncoding", 'Maybe[TsEncoding]'), ("tsAddChunkSize", 'Maybe[int]'), ("tsAddOnDuplicate", 'Maybe[TsDuplicatePolicy]'), ("tsAddIgnore", 'Maybe[TsIgnore]'), ("tsAddLabels", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]')])):  #94 (line in Coconut source)
    """
    data TsAddOpts = TsAddOpts {..}
    """  #104 (line in Coconut source)


    #: defaultTsAddOpts :: TsAddOpts
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('tsAddRetention', 'tsAddEncoding', 'tsAddChunkSize', 'tsAddOnDuplicate', 'tsAddIgnore', 'tsAddLabels')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        tsAddRetention: Maybe[int]  #94 (line in Coconut source)
        tsAddEncoding: Maybe[TsEncoding]  #94 (line in Coconut source)
        tsAddChunkSize: Maybe[int]  #94 (line in Coconut source)
        tsAddOnDuplicate: Maybe[TsDuplicatePolicy]  #94 (line in Coconut source)
        tsAddIgnore: Maybe[TsIgnore]  #94 (line in Coconut source)
        tsAddLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsAddRetention, tsAddEncoding, tsAddChunkSize, tsAddOnDuplicate, tsAddIgnore, tsAddLabels,) = _coconut.data_field_getters(6)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    def __new__(cls,  #94 (line in Coconut source)
        tsAddRetention: Maybe[int]=nothing,  #95 (line in Coconut source)
        tsAddEncoding: Maybe[TsEncoding]=nothing,  #96 (line in Coconut source)
        tsAddChunkSize: Maybe[int]=nothing,  #97 (line in Coconut source)
        tsAddOnDuplicate: Maybe[TsDuplicatePolicy]=nothing,  #98 (line in Coconut source)
        tsAddIgnore: Maybe[TsIgnore]=nothing,  #99 (line in Coconut source)
        tsAddLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[]):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsAddRetention, tsAddEncoding, tsAddChunkSize, tsAddOnDuplicate, tsAddIgnore, tsAddLabels))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #94 (line in Coconut source)
        _field_defaults = {"tsAddRetention": __new__.__defaults__[0], "tsAddEncoding": __new__.__defaults__[1], "tsAddChunkSize": __new__.__defaults__[2], "tsAddOnDuplicate": __new__.__defaults__[3], "tsAddIgnore": __new__.__defaults__[4], "tsAddLabels": __new__.__defaults__[5]}  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsAddRetention', 'tsAddEncoding', 'tsAddChunkSize', 'tsAddOnDuplicate', 'tsAddIgnore', 'tsAddLabels'))  #94 (line in Coconut source)

defaultTsAddOpts: TsAddOpts = TsAddOpts()  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)


class TsIncrByOpts(_coconut.NamedTuple("TsIncrByOpts", [("tsIncrByTimestamp", 'Maybe[ByteString]'), ("tsIncrByRetention", 'Maybe[int]'), ("tsIncrByUncompressed", 'bool'), ("tsIncrByChunkSize", 'Maybe[int]'), ("tsIncrByDuplicatePolicy", 'Maybe[TsDuplicatePolicy]'), ("tsIncrByIgnore", 'Maybe[TsIgnore]'), ("tsIncrByLabels", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]')])):  #111 (line in Coconut source)
    """
    data TsIncrByOpts = TsIncrByOpts {..}
    """  #122 (line in Coconut source)


    #: defaultTsIncrByOpts :: TsIncrByOpts
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('tsIncrByTimestamp', 'tsIncrByRetention', 'tsIncrByUncompressed', 'tsIncrByChunkSize', 'tsIncrByDuplicatePolicy', 'tsIncrByIgnore', 'tsIncrByLabels')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        tsIncrByTimestamp: Maybe[ByteString]  #111 (line in Coconut source)
        tsIncrByRetention: Maybe[int]  #111 (line in Coconut source)
        tsIncrByUncompressed: bool  #111 (line in Coconut source)
        tsIncrByChunkSize: Maybe[int]  #111 (line in Coconut source)
        tsIncrByDuplicatePolicy: Maybe[TsDuplicatePolicy]  #111 (line in Coconut source)
        tsIncrByIgnore: Maybe[TsIgnore]  #111 (line in Coconut source)
        tsIncrByLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsIncrByTimestamp, tsIncrByRetention, tsIncrByUncompressed, tsIncrByChunkSize, tsIncrByDuplicatePolicy, tsIncrByIgnore, tsIncrByLabels,) = _coconut.data_field_getters(7)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    def __new__(cls,  #111 (line in Coconut source)
        tsIncrByTimestamp: Maybe[ByteString]=nothing,  #112 (line in Coconut source)
        tsIncrByRetention: Maybe[int]=nothing,  #113 (line in Coconut source)
        tsIncrByUncompressed: bool=False,  #114 (line in Coconut source)
        tsIncrByChunkSize: Maybe[int]=nothing,  #115 (line in Coconut source)
        tsIncrByDuplicatePolicy: Maybe[TsDuplicatePolicy]=nothing,  #116 (line in Coconut source)
        tsIncrByIgnore: Maybe[TsIgnore]=nothing,  #117 (line in Coconut source)
        tsIncrByLabels: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[]):  #118 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsIncrByTimestamp, tsIncrByRetention, tsIncrByUncompressed, tsIncrByChunkSize, tsIncrByDuplicatePolicy, tsIncrByIgnore, tsIncrByLabels))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #111 (line in Coconut source)
        _field_defaults = {"tsIncrByTimestamp": __new__.__defaults__[0], "tsIncrByRetention": __new__.__defaults__[1], "tsIncrByUncompressed": __new__.__defaults__[2], "tsIncrByChunkSize": __new__.__defaults__[3], "tsIncrByDuplicatePolicy": __new__.__defaults__[4], "tsIncrByIgnore": __new__.__defaults__[5], "tsIncrByLabels": __new__.__defaults__[6]}  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsIncrByTimestamp', 'tsIncrByRetention', 'tsIncrByUncompressed', 'tsIncrByChunkSize', 'tsIncrByDuplicatePolicy', 'tsIncrByIgnore', 'tsIncrByLabels'))  #111 (line in Coconut source)

defaultTsIncrByOpts: TsIncrByOpts = TsIncrByOpts()  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


class TsGetOpts(_coconut.NamedTuple("TsGetOpts", [("tsGetLatest", 'bool')])):  #129 (line in Coconut source)
    """
    data TsGetOpts = TsGetOpts {..}
    """  #132 (line in Coconut source)


    #: defaultTsGetOpts :: TsGetOpts
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('tsGetLatest',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        tsGetLatest: bool  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsGetLatest,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    def __new__(cls, tsGetLatest: bool=False):  #129 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsGetLatest,))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #129 (line in Coconut source)
        _field_defaults = {"tsGetLatest": __new__.__defaults__[0]}  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsGetLatest',))  #129 (line in Coconut source)

defaultTsGetOpts: TsGetOpts = TsGetOpts()  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


class _coconut_union_TsAggregator(_coconut.union_base):  #139 (line in Coconut source)
    """
    data TsAggregator = TsAggAvg | TsAggFirst | TsAggLast | TsAggMin | TsAggMax |
        TsAggSum | TsAggRange | TsAggCount | TsAggStdP | TsAggStdS | TsAggVarP |
        TsAggVarS | TsAggTwa | TsAggCountNaN | TsAggCountAll
    """  #144 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsAggAvg], _coconut.typing.Type[TsAggFirst], _coconut.typing.Type[TsAggLast], _coconut.typing.Type[TsAggMin], _coconut.typing.Type[TsAggMax], _coconut.typing.Type[TsAggSum], _coconut.typing.Type[TsAggRange], _coconut.typing.Type[TsAggCount], _coconut.typing.Type[TsAggStdP], _coconut.typing.Type[TsAggStdS], _coconut.typing.Type[TsAggVarP], _coconut.typing.Type[TsAggVarS], _coconut.typing.Type[TsAggTwa], _coconut.typing.Type[TsAggCountNaN], _coconut.typing.Type[TsAggCountAll]], ...]]'  #139 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsAggregator]]'  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_union_variants = ('TsAggAvg', 'TsAggFirst', 'TsAggLast', 'TsAggMin', 'TsAggMax', 'TsAggSum', 'TsAggRange', 'TsAggCount', 'TsAggStdP', 'TsAggStdS', 'TsAggVarP', 'TsAggVarS', 'TsAggTwa', 'TsAggCountNaN', 'TsAggCountAll')  #139 (line in Coconut source)

    if TYPE_CHECKING:  #162 (line in Coconut source)
        def __encode__(self: TsAggregator) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #162 (line in Coconut source)
                if _coconut.isinstance(self, TsAggAvg) or _coconut.isinstance(self, TsAggFirst) or _coconut.isinstance(self, TsAggLast) or _coconut.isinstance(self, TsAggMin) or _coconut.isinstance(self, TsAggMax) or _coconut.isinstance(self, TsAggSum) or _coconut.isinstance(self, TsAggRange) or _coconut.isinstance(self, TsAggCount) or _coconut.isinstance(self, TsAggStdP) or _coconut.isinstance(self, TsAggStdS) or _coconut.isinstance(self, TsAggVarP) or _coconut.isinstance(self, TsAggVarS) or _coconut.isinstance(self, TsAggTwa) or _coconut.isinstance(self, TsAggCountNaN) or _coconut.isinstance(self, TsAggCountAll):  #162 (line in Coconut source)
                    pass  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #162 (line in Coconut source)
            if _coconut.isinstance(self, TsAggAvg):  #164 (line in Coconut source)
                return b"avg"  #164 (line in Coconut source)
            if _coconut.isinstance(self, TsAggFirst):  #165 (line in Coconut source)
                return b"first"  #165 (line in Coconut source)
            if _coconut.isinstance(self, TsAggLast):  #166 (line in Coconut source)
                return b"last"  #166 (line in Coconut source)
            if _coconut.isinstance(self, TsAggMin):  #167 (line in Coconut source)
                return b"min"  #167 (line in Coconut source)
            if _coconut.isinstance(self, TsAggMax):  #168 (line in Coconut source)
                return b"max"  #168 (line in Coconut source)
            if _coconut.isinstance(self, TsAggSum):  #169 (line in Coconut source)
                return b"sum"  #169 (line in Coconut source)
            if _coconut.isinstance(self, TsAggRange):  #170 (line in Coconut source)
                return b"range"  #170 (line in Coconut source)
            if _coconut.isinstance(self, TsAggCount):  #171 (line in Coconut source)
                return b"count"  #171 (line in Coconut source)
            if _coconut.isinstance(self, TsAggStdP):  #172 (line in Coconut source)
                return b"std.p"  #172 (line in Coconut source)
            if _coconut.isinstance(self, TsAggStdS):  #173 (line in Coconut source)
                return b"std.s"  #173 (line in Coconut source)
            if _coconut.isinstance(self, TsAggVarP):  #174 (line in Coconut source)
                return b"var.p"  #174 (line in Coconut source)
            if _coconut.isinstance(self, TsAggVarS):  #175 (line in Coconut source)
                return b"var.s"  #175 (line in Coconut source)
            if _coconut.isinstance(self, TsAggTwa):  #176 (line in Coconut source)
                return b"twa"  #176 (line in Coconut source)
            if _coconut.isinstance(self, TsAggCountNaN):  #177 (line in Coconut source)
                return b"countnan"  #177 (line in Coconut source)
            if _coconut.isinstance(self, TsAggCountAll):  #178 (line in Coconut source)
                return b"countall"  #178 (line in Coconut source)


            raise _coconut.NotImplementedError  #162 (line in Coconut source)
    else:  #162 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #162 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #162 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #162 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #162 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
            if not _coconut_match_check_2:  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #164 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TsAggAvg):  #164 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TsAggAvg and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, TsAggAvg, 'TsAggAvg', 0)  #164 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_2 = True  #164 (line in Coconut source)
                if _coconut_match_check_2:  #164 (line in Coconut source)

                    return b"avg"  #164 (line in Coconut source)

            if not _coconut_match_check_2:  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #165 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TsAggFirst):  #165 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TsAggFirst and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, TsAggFirst, 'TsAggFirst', 0)  #165 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #165 (line in Coconut source)
                            if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                _coconut_match_check_2 = True  #165 (line in Coconut source)
                if _coconut_match_check_2:  #165 (line in Coconut source)

                    return b"first"  #165 (line in Coconut source)

            if not _coconut_match_check_2:  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, TsAggLast):  #166 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TsAggLast and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, TsAggLast, 'TsAggLast', 0)  #166 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_2 = True  #166 (line in Coconut source)
                if _coconut_match_check_2:  #166 (line in Coconut source)

                    return b"last"  #166 (line in Coconut source)

            if not _coconut_match_check_2:  #167 (line in Coconut source)
                if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, TsAggMin):  #167 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is TsAggMin and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, TsAggMin, 'TsAggMin', 0)  #167 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_2 = True  #167 (line in Coconut source)
                if _coconut_match_check_2:  #167 (line in Coconut source)

                    return b"min"  #167 (line in Coconut source)

            if not _coconut_match_check_2:  #168 (line in Coconut source)
                if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, TsAggMax):  #168 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TsAggMax and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, TsAggMax, 'TsAggMax', 0)  #168 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #168 (line in Coconut source)
                            if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                _coconut_match_check_2 = True  #168 (line in Coconut source)
                if _coconut_match_check_2:  #168 (line in Coconut source)

                    return b"max"  #168 (line in Coconut source)

            if not _coconut_match_check_2:  #169 (line in Coconut source)
                if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #169 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, TsAggSum):  #169 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is TsAggSum and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, TsAggSum, 'TsAggSum', 0)  #169 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #169 (line in Coconut source)
                            if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                _coconut_match_check_2 = True  #169 (line in Coconut source)
                if _coconut_match_check_2:  #169 (line in Coconut source)

                    return b"sum"  #169 (line in Coconut source)

            if not _coconut_match_check_2:  #170 (line in Coconut source)
                if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #170 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, TsAggRange):  #170 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is TsAggRange and _coconut.len(_coconut_match_temp_28) == 0 else _coconut_match_data_fields(_coconut_match_temp_28, TsAggRange, 'TsAggRange', 0)  #170 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_2 = True  #170 (line in Coconut source)
                if _coconut_match_check_2:  #170 (line in Coconut source)

                    return b"range"  #170 (line in Coconut source)

            if not _coconut_match_check_2:  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, TsAggCount):  #171 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is TsAggCount and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, TsAggCount, 'TsAggCount', 0)  #171 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_2 = True  #171 (line in Coconut source)
                if _coconut_match_check_2:  #171 (line in Coconut source)

                    return b"count"  #171 (line in Coconut source)

            if not _coconut_match_check_2:  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, TsAggStdP):  #172 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is TsAggStdP and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, TsAggStdP, 'TsAggStdP', 0)  #172 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_2 = True  #172 (line in Coconut source)
                if _coconut_match_check_2:  #172 (line in Coconut source)

                    return b"std.p"  #172 (line in Coconut source)

            if not _coconut_match_check_2:  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, TsAggStdS):  #173 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is TsAggStdS and _coconut.len(_coconut_match_temp_34) == 0 else _coconut_match_data_fields(_coconut_match_temp_34, TsAggStdS, 'TsAggStdS', 0)  #173 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_2 = True  #173 (line in Coconut source)
                if _coconut_match_check_2:  #173 (line in Coconut source)

                    return b"std.s"  #173 (line in Coconut source)

            if not _coconut_match_check_2:  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, TsAggVarP):  #174 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is TsAggVarP and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, TsAggVarP, 'TsAggVarP', 0)  #174 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #174 (line in Coconut source)
                            if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                _coconut_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_match_check_2:  #174 (line in Coconut source)

                    return b"var.p"  #174 (line in Coconut source)

            if not _coconut_match_check_2:  #175 (line in Coconut source)
                if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #175 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, TsAggVarS):  #175 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is TsAggVarS and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, TsAggVarS, 'TsAggVarS', 0)  #175 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #175 (line in Coconut source)
                            if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                _coconut_match_check_2 = True  #175 (line in Coconut source)
                if _coconut_match_check_2:  #175 (line in Coconut source)

                    return b"var.s"  #175 (line in Coconut source)

            if not _coconut_match_check_2:  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, TsAggTwa):  #176 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is TsAggTwa and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, TsAggTwa, 'TsAggTwa', 0)  #176 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_2 = True  #176 (line in Coconut source)
                if _coconut_match_check_2:  #176 (line in Coconut source)

                    return b"twa"  #176 (line in Coconut source)

            if not _coconut_match_check_2:  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, TsAggCountNaN):  #177 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is TsAggCountNaN and _coconut.len(_coconut_match_temp_42) == 0 else _coconut_match_data_fields(_coconut_match_temp_42, TsAggCountNaN, 'TsAggCountNaN', 0)  #177 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_2 = True  #177 (line in Coconut source)
                if _coconut_match_check_2:  #177 (line in Coconut source)

                    return b"countnan"  #177 (line in Coconut source)

            if not _coconut_match_check_2:  #178 (line in Coconut source)
                if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, TsAggCountAll):  #178 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is TsAggCountAll and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, TsAggCountAll, 'TsAggCountAll', 0)  #178 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_2 = True  #178 (line in Coconut source)
                if _coconut_match_check_2:  #178 (line in Coconut source)

                    return b"countall"  #178 (line in Coconut source)



            if _coconut_match_check_2 is False:  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #139 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsAggregator = _coconut.class_named(_coconut_py_str('TsAggregator'))(_coconut_union_TsAggregator)  #139 (line in Coconut source)
class TsAggAvg(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggAvg", ()), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ()  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)

class TsAggFirst(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggFirst", ()), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ()  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)

class TsAggLast(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggLast", ()), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ()  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)

class TsAggMin(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggMin", ()), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ()  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)

class TsAggMax(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggMax", ()), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ()  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)

class TsAggSum(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggSum", ()), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ()  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)

class TsAggRange(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggRange", ()), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ()  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

class TsAggCount(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggCount", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class TsAggStdP(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggStdP", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class TsAggStdS(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggStdS", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class TsAggVarP(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggVarP", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class TsAggVarS(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggVarS", ()), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ()  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

class TsAggTwa(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggTwa", ()), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ()  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

class TsAggCountNaN(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggCountNaN", ()), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ()  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)

class TsAggCountAll(_coconut_union_TsAggregator, _coconut.collections.namedtuple("TsAggCountAll", ()), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ()  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    TsAggregator: _coconut.typing.TypeAlias = TsAggAvg | TsAggFirst | TsAggLast | TsAggMin | TsAggMax | TsAggSum | TsAggRange | TsAggCount | TsAggStdP | TsAggStdS | TsAggVarP | TsAggVarS | TsAggTwa | TsAggCountNaN | TsAggCountAll  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _coconut_union_TsAggregator.__union_variants__ = (TsAggAvg, TsAggFirst, TsAggLast, TsAggMin, TsAggMax, TsAggSum, TsAggRange, TsAggCount, TsAggStdP, TsAggStdS, TsAggVarP, TsAggVarS, TsAggTwa, TsAggCountNaN, TsAggCountAll)  #139 (line in Coconut source)
    _coconut_union_TsAggregator.__union__ = _coconut_union_TsAggregator  #139 (line in Coconut source)
    TsAggregator = _coconut_union_TsAggregator  #139 (line in Coconut source)

class TsAggregators(_coconut.NamedTuple("TsAggregators", [("unTsAggregators", '_coconut.typing.Sequence[TsAggregator]')])):  #181 (line in Coconut source)
    """
    newtype TsAggregators = TsAggregators {unTsAggregators :: NonEmpty TsAggregator}
    """  #184 (line in Coconut source)

    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('unTsAggregators',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        unTsAggregators: _coconut.typing.Sequence[TsAggregator]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTsAggregators,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

    def __encode__(self) -> bytes:  #186 (line in Coconut source)
        return b",".join(map(encode, self.unTsAggregators))  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTsAggregators',))  #186 (line in Coconut source)

class _coconut_union_TsBucketTimestamp(_coconut.union_base):  #189 (line in Coconut source)
    """
    data TsBucketTimestamp = TsBucketStart | TsBucketEnd | TsBucketMid
    """  #192 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsBucketStart], _coconut.typing.Type[TsBucketEnd], _coconut.typing.Type[TsBucketMid]], ...]]'  #189 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsBucketTimestamp]]'  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        _coconut_union_variants = ('TsBucketStart', 'TsBucketEnd', 'TsBucketMid')  #189 (line in Coconut source)

    if TYPE_CHECKING:  #198 (line in Coconut source)
        def __encode__(self: TsBucketTimestamp) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #198 (line in Coconut source)
                if _coconut.isinstance(self, TsBucketStart) or _coconut.isinstance(self, TsBucketEnd) or _coconut.isinstance(self, TsBucketMid):  #198 (line in Coconut source)
                    pass  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #198 (line in Coconut source)
            if _coconut.isinstance(self, TsBucketStart):  #200 (line in Coconut source)
                return b"-"  #200 (line in Coconut source)
            if _coconut.isinstance(self, TsBucketEnd):  #201 (line in Coconut source)
                return b"+"  #201 (line in Coconut source)
            if _coconut.isinstance(self, TsBucketMid):  #202 (line in Coconut source)
                return b"~"  #202 (line in Coconut source)


            raise _coconut.NotImplementedError  #198 (line in Coconut source)
    else:  #198 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #198 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #198 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #198 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
            if not _coconut_match_check_3:  #200 (line in Coconut source)
                if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, TsBucketStart):  #200 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is TsBucketStart and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, TsBucketStart, 'TsBucketStart', 0)  #200 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_3 = True  #200 (line in Coconut source)
                if _coconut_match_check_3:  #200 (line in Coconut source)

                    return b"-"  #200 (line in Coconut source)

            if not _coconut_match_check_3:  #201 (line in Coconut source)
                if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, TsBucketEnd):  #201 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is TsBucketEnd and _coconut.len(_coconut_match_temp_48) == 0 else _coconut_match_data_fields(_coconut_match_temp_48, TsBucketEnd, 'TsBucketEnd', 0)  #201 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_3 = True  #201 (line in Coconut source)
                if _coconut_match_check_3:  #201 (line in Coconut source)

                    return b"+"  #201 (line in Coconut source)

            if not _coconut_match_check_3:  #202 (line in Coconut source)
                if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, TsBucketMid):  #202 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is TsBucketMid and _coconut.len(_coconut_match_temp_50) == 0 else _coconut_match_data_fields(_coconut_match_temp_50, TsBucketMid, 'TsBucketMid', 0)  #202 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #202 (line in Coconut source)
                            if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                _coconut_match_check_3 = True  #202 (line in Coconut source)
                if _coconut_match_check_3:  #202 (line in Coconut source)

                    return b"~"  #202 (line in Coconut source)



            if _coconut_match_check_3 is False:  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #189 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsBucketTimestamp = _coconut.class_named(_coconut_py_str('TsBucketTimestamp'))(_coconut_union_TsBucketTimestamp)  #189 (line in Coconut source)
class TsBucketStart(_coconut_union_TsBucketTimestamp, _coconut.collections.namedtuple("TsBucketStart", ()), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ()  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

class TsBucketEnd(_coconut_union_TsBucketTimestamp, _coconut.collections.namedtuple("TsBucketEnd", ()), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ()  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

class TsBucketMid(_coconut_union_TsBucketTimestamp, _coconut.collections.namedtuple("TsBucketMid", ()), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    TsBucketTimestamp: _coconut.typing.TypeAlias = TsBucketStart | TsBucketEnd | TsBucketMid  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    _coconut_union_TsBucketTimestamp.__union_variants__ = (TsBucketStart, TsBucketEnd, TsBucketMid)  #189 (line in Coconut source)
    _coconut_union_TsBucketTimestamp.__union__ = _coconut_union_TsBucketTimestamp  #189 (line in Coconut source)
    TsBucketTimestamp = _coconut_union_TsBucketTimestamp  #189 (line in Coconut source)

class TsAggregationOpts(_coconut.NamedTuple("TsAggregationOpts", [("tsAggregationAlign", 'Maybe[ByteString]'), ("tsAggregationType", 'TsAggregators'), ("tsAggregationBucketDuration", 'int'), ("tsAggregationBucketTimestamp", 'Maybe[TsBucketTimestamp]'), ("tsAggregationEmpty", 'bool')])):  #205 (line in Coconut source)
    """
    data TsAggregationOpts = TsAggregationOpts {..}
    """  #214 (line in Coconut source)


    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('tsAggregationAlign', 'tsAggregationType', 'tsAggregationBucketDuration', 'tsAggregationBucketTimestamp', 'tsAggregationEmpty')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        tsAggregationAlign: Maybe[ByteString]  #205 (line in Coconut source)
        tsAggregationType: TsAggregators  #205 (line in Coconut source)
        tsAggregationBucketDuration: int  #205 (line in Coconut source)
        tsAggregationBucketTimestamp: Maybe[TsBucketTimestamp]  #205 (line in Coconut source)
        tsAggregationEmpty: bool  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsAggregationAlign, tsAggregationType, tsAggregationBucketDuration, tsAggregationBucketTimestamp, tsAggregationEmpty,) = _coconut.data_field_getters(5)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsAggregationAlign', 'tsAggregationType', 'tsAggregationBucketDuration', 'tsAggregationBucketTimestamp', 'tsAggregationEmpty'))  #205 (line in Coconut source)

class TsRangeOpts(_coconut.NamedTuple("TsRangeOpts", [("tsRangeLatest", 'bool'), ("tsRangeFilterByTs", '_coconut.typing.Sequence[int]'), ("tsRangeFilterByValue", 'Maybe[(_coconut.typing.Tuple[float, float])]'), ("tsRangeCount", 'Maybe[int]'), ("tsRangeAggregation", 'Maybe[TsAggregationOpts]')])):  #217 (line in Coconut source)
    """
    data TsRangeOpts = TsRangeOpts {..}
    """  #226 (line in Coconut source)


    #: defaultTsRangeOpts :: TsRangeOpts
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('tsRangeLatest', 'tsRangeFilterByTs', 'tsRangeFilterByValue', 'tsRangeCount', 'tsRangeAggregation')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        tsRangeLatest: bool  #217 (line in Coconut source)
        tsRangeFilterByTs: _coconut.typing.Sequence[int]  #217 (line in Coconut source)
        tsRangeFilterByValue: Maybe[(_coconut.typing.Tuple[float, float])]  #217 (line in Coconut source)
        tsRangeCount: Maybe[int]  #217 (line in Coconut source)
        tsRangeAggregation: Maybe[TsAggregationOpts]  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsRangeLatest, tsRangeFilterByTs, tsRangeFilterByValue, tsRangeCount, tsRangeAggregation,) = _coconut.data_field_getters(5)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    def __new__(cls,  #217 (line in Coconut source)
        tsRangeLatest: bool=False,  #218 (line in Coconut source)
        tsRangeFilterByTs: _coconut.typing.Sequence[int]=[],  #219 (line in Coconut source)
        tsRangeFilterByValue: Maybe[(_coconut.typing.Tuple[float, float])]=nothing,  #220 (line in Coconut source)
        tsRangeCount: Maybe[int]=nothing,  #221 (line in Coconut source)
        tsRangeAggregation: Maybe[TsAggregationOpts]=nothing):  #222 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsRangeLatest, tsRangeFilterByTs, tsRangeFilterByValue, tsRangeCount, tsRangeAggregation))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #217 (line in Coconut source)
        _field_defaults = {"tsRangeLatest": __new__.__defaults__[0], "tsRangeFilterByTs": __new__.__defaults__[1], "tsRangeFilterByValue": __new__.__defaults__[2], "tsRangeCount": __new__.__defaults__[3], "tsRangeAggregation": __new__.__defaults__[4]}  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsRangeLatest', 'tsRangeFilterByTs', 'tsRangeFilterByValue', 'tsRangeCount', 'tsRangeAggregation'))  #217 (line in Coconut source)

defaultTsRangeOpts: TsRangeOpts = TsRangeOpts()  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)


class _coconut_union_TsLabelSelection(_coconut.union_base):  #233 (line in Coconut source)
    """
    data TsLabelSelection = TsWithLabels | TsSelectedLabels (NonEmpty ByteString)
    """  #236 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    if TYPE_CHECKING:  #233 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsWithLabels], _coconut.typing.Type[TsSelectedLabels]], ...]]'  #233 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsLabelSelection]]'  #233 (line in Coconut source)
    else:  #233 (line in Coconut source)
        _coconut_union_variants = ('TsWithLabels', 'TsSelectedLabels')  #233 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsLabelSelection = _coconut.class_named(_coconut_py_str('TsLabelSelection'))(_coconut_union_TsLabelSelection)  #233 (line in Coconut source)
class TsWithLabels(_coconut_union_TsLabelSelection, _coconut.collections.namedtuple("TsWithLabels", ()), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ()  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)

class TsSelectedLabels(_coconut_union_TsLabelSelection, _coconut.NamedTuple("TsSelectedLabels", [("x", '_coconut.typing.Sequence[ByteString]')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('x',)  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        x: _coconut.typing.Sequence[ByteString]  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #238 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    TsLabelSelection: _coconut.typing.TypeAlias = TsWithLabels | TsSelectedLabels  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    _coconut_union_TsLabelSelection.__union_variants__ = (TsWithLabels, TsSelectedLabels)  #233 (line in Coconut source)
    _coconut_union_TsLabelSelection.__union__ = _coconut_union_TsLabelSelection  #233 (line in Coconut source)
    TsLabelSelection = _coconut_union_TsLabelSelection  #233 (line in Coconut source)

class TsGroupByReduce(_coconut.NamedTuple("TsGroupByReduce", [("tsGroupByLabel", 'ByteString'), ("tsGroupByReducer", 'TsAggregator')])):  #241 (line in Coconut source)
    """
    data TsGroupByReduce = TsGroupByReduce {..}
    """  #244 (line in Coconut source)


    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('tsGroupByLabel', 'tsGroupByReducer')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        tsGroupByLabel: ByteString  #241 (line in Coconut source)
        tsGroupByReducer: TsAggregator  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsGroupByLabel, tsGroupByReducer,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsGroupByLabel', 'tsGroupByReducer'))  #241 (line in Coconut source)

class TsMGetOpts(_coconut.NamedTuple("TsMGetOpts", [("tsMGetLatest", 'bool'), ("tsMGetLabels", 'Maybe[TsLabelSelection]')])):  #247 (line in Coconut source)
    """
    data TsMGetOpts = TsMGetOpts {..}
    """  #253 (line in Coconut source)


    #: defaultTsMGetOpts :: TsMGetOpts
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('tsMGetLatest', 'tsMGetLabels')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        tsMGetLatest: bool  #247 (line in Coconut source)
        tsMGetLabels: Maybe[TsLabelSelection]  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsMGetLatest, tsMGetLabels,) = _coconut.data_field_getters(2)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    def __new__(cls,  #247 (line in Coconut source)
        tsMGetLatest: bool=False,  #248 (line in Coconut source)
        tsMGetLabels: Maybe[TsLabelSelection]=nothing):  #249 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsMGetLatest, tsMGetLabels))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #247 (line in Coconut source)
        _field_defaults = {"tsMGetLatest": __new__.__defaults__[0], "tsMGetLabels": __new__.__defaults__[1]}  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsMGetLatest', 'tsMGetLabels'))  #247 (line in Coconut source)

defaultTsMGetOpts: TsMGetOpts = TsMGetOpts()  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)


class TsMRangeOpts(_coconut.NamedTuple("TsMRangeOpts", [("tsMRangeLatest", 'bool'), ("tsMRangeFilterByTs", '_coconut.typing.Sequence[int]'), ("tsMRangeFilterByValue", 'Maybe[(_coconut.typing.Tuple[float, float])]'), ("tsMRangeLabels", 'Maybe[TsLabelSelection]'), ("tsMRangeCount", 'Maybe[int]'), ("tsMRangeAggregation", 'Maybe[TsAggregationOpts]'), ("tsMRangeGroupByReduce", 'Maybe[TsGroupByReduce]')])):  #260 (line in Coconut source)
    """
    data TsMRangeOpts = TsMRangeOpts {..}
    """  #271 (line in Coconut source)


    #: defaultTsMRangeOpts :: TsMRangeOpts
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('tsMRangeLatest', 'tsMRangeFilterByTs', 'tsMRangeFilterByValue', 'tsMRangeLabels', 'tsMRangeCount', 'tsMRangeAggregation', 'tsMRangeGroupByReduce')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        tsMRangeLatest: bool  #260 (line in Coconut source)
        tsMRangeFilterByTs: _coconut.typing.Sequence[int]  #260 (line in Coconut source)
        tsMRangeFilterByValue: Maybe[(_coconut.typing.Tuple[float, float])]  #260 (line in Coconut source)
        tsMRangeLabels: Maybe[TsLabelSelection]  #260 (line in Coconut source)
        tsMRangeCount: Maybe[int]  #260 (line in Coconut source)
        tsMRangeAggregation: Maybe[TsAggregationOpts]  #260 (line in Coconut source)
        tsMRangeGroupByReduce: Maybe[TsGroupByReduce]  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tsMRangeLatest, tsMRangeFilterByTs, tsMRangeFilterByValue, tsMRangeLabels, tsMRangeCount, tsMRangeAggregation, tsMRangeGroupByReduce,) = _coconut.data_field_getters(7)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    def __new__(cls,  #260 (line in Coconut source)
        tsMRangeLatest: bool=False,  #261 (line in Coconut source)
        tsMRangeFilterByTs: _coconut.typing.Sequence[int]=[],  #262 (line in Coconut source)
        tsMRangeFilterByValue: Maybe[(_coconut.typing.Tuple[float, float])]=nothing,  #263 (line in Coconut source)
        tsMRangeLabels: Maybe[TsLabelSelection]=nothing,  #264 (line in Coconut source)
        tsMRangeCount: Maybe[int]=nothing,  #265 (line in Coconut source)
        tsMRangeAggregation: Maybe[TsAggregationOpts]=nothing,  #266 (line in Coconut source)
        tsMRangeGroupByReduce: Maybe[TsGroupByReduce]=nothing):  #267 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tsMRangeLatest, tsMRangeFilterByTs, tsMRangeFilterByValue, tsMRangeLabels, tsMRangeCount, tsMRangeAggregation, tsMRangeGroupByReduce))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #260 (line in Coconut source)
        _field_defaults = {"tsMRangeLatest": __new__.__defaults__[0], "tsMRangeFilterByTs": __new__.__defaults__[1], "tsMRangeFilterByValue": __new__.__defaults__[2], "tsMRangeLabels": __new__.__defaults__[3], "tsMRangeCount": __new__.__defaults__[4], "tsMRangeAggregation": __new__.__defaults__[5], "tsMRangeGroupByReduce": __new__.__defaults__[6]}  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tsMRangeLatest', 'tsMRangeFilterByTs', 'tsMRangeFilterByValue', 'tsMRangeLabels', 'tsMRangeCount', 'tsMRangeAggregation', 'tsMRangeGroupByReduce'))  #260 (line in Coconut source)

defaultTsMRangeOpts: TsMRangeOpts = TsMRangeOpts()  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)


class _coconut_union_TsInfoOpts(_coconut.union_base):  #278 (line in Coconut source)
    """
    data TsInfoOpts = TsInfoDefault | TsInfoDebug
    """  #281 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    if TYPE_CHECKING:  #278 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TsInfoDefault], _coconut.typing.Type[TsInfoDebug]], ...]]'  #278 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TsInfoOpts]]'  #278 (line in Coconut source)
    else:  #278 (line in Coconut source)
        _coconut_union_variants = ('TsInfoDefault', 'TsInfoDebug')  #278 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TsInfoOpts = _coconut.class_named(_coconut_py_str('TsInfoOpts'))(_coconut_union_TsInfoOpts)  #278 (line in Coconut source)
class TsInfoDefault(_coconut_union_TsInfoOpts, _coconut.collections.namedtuple("TsInfoDefault", ()), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ()  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

class TsInfoDebug(_coconut_union_TsInfoOpts, _coconut.collections.namedtuple("TsInfoDebug", ()), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ()  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)



if TYPE_CHECKING:  #278 (line in Coconut source)
    TsInfoOpts: _coconut.typing.TypeAlias = TsInfoDefault | TsInfoDebug  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    _coconut_union_TsInfoOpts.__union_variants__ = (TsInfoDefault, TsInfoDebug)  #278 (line in Coconut source)
    _coconut_union_TsInfoOpts.__union__ = _coconut_union_TsInfoOpts  #278 (line in Coconut source)
    TsInfoOpts = _coconut_union_TsInfoOpts  #278 (line in Coconut source)

if TYPE_CHECKING:  #286 (line in Coconut source)
    def _tsLabelsToArgs(x: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]) -> T.List[T.Any]:  #286 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #288 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0:  #288 (line in Coconut source)
            return []  #288 (line in Coconut source)
        labels = x  #289 (line in Coconut source)
        return ["LABELS", *flatten(labels)]  #289 (line in Coconut source)


else:  #286 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]', "return": 'T.List[T.Any]'})  #286 (line in Coconut source)
    def _tsLabelsToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        if not _coconut_match_check_4:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #288 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 0):  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_4 = True  #288 (line in Coconut source)
            if _coconut_match_check_4:  #288 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #288 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                return []  #288 (line in Coconut source)

        if not _coconut_match_check_4:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("labels" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("labels")  #289 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_match_temp_53  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_4 = True  #289 (line in Coconut source)
            if _coconut_match_check_4:  #289 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #289 (line in Coconut source)

                return ["LABELS", *flatten(labels)]  #289 (line in Coconut source)



        if _coconut_match_check_4 is False:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tsLabelsToArgs', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)




def _tsIgnoreToArgs(opts: TsIgnore) -> T.List[T.Any]:  #292 (line in Coconut source)
    return ["IGNORE", opts.tsIgnoreMaxTimeDiff, opts.tsIgnoreMaxValDiff]  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsIgnoreToArgs)  #292 (line in Coconut source)


def _tsCreateOptsToArgs(opts: TsCreateOpts) -> T.List[T.Any]:  #296 (line in Coconut source)
    return [  #297 (line in Coconut source)
        *option(opts.tsCreateRetention, "RETENTION"),  #298 (line in Coconut source)
        *option(opts.tsCreateEncoding, "ENCODING"),  #299 (line in Coconut source)
        *option(opts.tsCreateChunkSize, "CHUNK_SIZE"),  #300 (line in Coconut source)
        *option(opts.tsCreateDuplicatePolicy, "DUPLICATE_POLICY"),  #301 (line in Coconut source)
        *maybe([], _tsIgnoreToArgs, opts.tsCreateIgnore),  #302 (line in Coconut source)
        *_tsLabelsToArgs(opts.tsCreateLabels)]  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsCreateOptsToArgs)  #296 (line in Coconut source)


def _tsAlterOptsToArgs(opts: TsAlterOpts) -> T.List[T.Any]:  #307 (line in Coconut source)
    return [  #308 (line in Coconut source)
        *option(opts.tsAlterRetention, "RETENTION"),  #309 (line in Coconut source)
        *option(opts.tsAlterChunkSize, "CHUNK_SIZE"),  #310 (line in Coconut source)
        *option(opts.tsAlterDuplicatePolicy, "DUPLICATE_POLICY"),  #311 (line in Coconut source)
        *_tsLabelsToArgs(opts.tsAlterLabels)]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsAlterOptsToArgs)  #307 (line in Coconut source)


def _tsAddOptsToArgs(opts: TsAddOpts) -> T.List[T.Any]:  #316 (line in Coconut source)
    return [  #317 (line in Coconut source)
        *option(opts.tsAddRetention, "RETENTION"),  #318 (line in Coconut source)
        *option(opts.tsAddEncoding, "ENCODING"),  #319 (line in Coconut source)
        *option(opts.tsAddChunkSize, "CHUNK_SIZE"),  #320 (line in Coconut source)
        *option(opts.tsAddOnDuplicate, "ON_DUPLICATE"),  #321 (line in Coconut source)
        *maybe([], _tsIgnoreToArgs, opts.tsAddIgnore),  #322 (line in Coconut source)
        *_tsLabelsToArgs(opts.tsAddLabels)]  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsAddOptsToArgs)  #316 (line in Coconut source)


def _tsIncrByOptsToArgs(opts: TsIncrByOpts) -> T.List[T.Any]:  #327 (line in Coconut source)
    return [  #328 (line in Coconut source)
        *option(opts.tsIncrByTimestamp, "TIMESTAMP"),  #329 (line in Coconut source)
        *option(opts.tsIncrByRetention, "RETENTION"),  #330 (line in Coconut source)
        *flag(opts.tsIncrByUncompressed, "UNCOMPRESSED"),  #331 (line in Coconut source)
        *option(opts.tsIncrByChunkSize, "CHUNK_SIZE"),  #332 (line in Coconut source)
        *option(opts.tsIncrByDuplicatePolicy, "DUPLICATE_POLICY"),  #333 (line in Coconut source)
        *maybe([], _tsIgnoreToArgs, opts.tsIncrByIgnore),  #334 (line in Coconut source)
        *_tsLabelsToArgs(opts.tsIncrByLabels)]  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsIncrByOptsToArgs)  #327 (line in Coconut source)


def _tsAggregationToArgs(opts: TsAggregationOpts) -> T.List[T.Any]:  #339 (line in Coconut source)
    return [  #340 (line in Coconut source)
        *option(opts.tsAggregationAlign, "ALIGN"),  #341 (line in Coconut source)
        "AGGREGATION",  #342 (line in Coconut source)
        opts.tsAggregationType,  #343 (line in Coconut source)
        opts.tsAggregationBucketDuration,  #344 (line in Coconut source)
        *option(opts.tsAggregationBucketTimestamp, "BUCKETTIMESTAMP"),  #345 (line in Coconut source)
        *flag(opts.tsAggregationEmpty, "EMPTY")]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsAggregationToArgs)  #339 (line in Coconut source)


def _tsRangeOptsToArgs(opts: TsRangeOpts) -> T.List[T.Any]:  #350 (line in Coconut source)
    return [  #351 (line in Coconut source)
        *flag(opts.tsRangeLatest, "LATEST"),  #352 (line in Coconut source)
        *flag(bool(opts.tsRangeFilterByTs), "FILTER_BY_TS"),  #353 (line in Coconut source)
        *opts.tsRangeFilterByTs,  #354 (line in Coconut source)
        *pair(opts.tsRangeFilterByValue, "FILTER_BY_VALUE"),  #355 (line in Coconut source)
        *option(opts.tsRangeCount, "COUNT"),  #356 (line in Coconut source)
        *maybe([], _tsAggregationToArgs, opts.tsRangeAggregation)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsRangeOptsToArgs)  #350 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    def _tsLabelSelectionToArgs(x: TsLabelSelection) -> T.List[T.Any]:  #361 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #361 (line in Coconut source)
            if _coconut.isinstance(x, TsWithLabels) or _coconut.isinstance(x, TsSelectedLabels):  #361 (line in Coconut source)
                pass  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(x)  #361 (line in Coconut source)
        if _coconut.isinstance(x, TsWithLabels):  #363 (line in Coconut source)
            return ["WITHLABELS",]  #363 (line in Coconut source)
        if _coconut.isinstance(x, TsSelectedLabels):  #364 (line in Coconut source)
            labels = x.x  #364 (line in Coconut source)
            return ["SELECTED_LABELS", *labels]  #364 (line in Coconut source)


        raise _coconut.NotImplementedError  #361 (line in Coconut source)
else:  #361 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'TsLabelSelection', "return": 'T.List[T.Any]'})  #361 (line in Coconut source)
    def _tsLabelSelectionToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        if not _coconut_match_check_5:  #363 (line in Coconut source)
            if _coconut_match_args_len == 1:  #363 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, TsWithLabels):  #363 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is TsWithLabels and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, TsWithLabels, 'TsWithLabels', 0)  #363 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_5 = True  #363 (line in Coconut source)
            if _coconut_match_check_5:  #363 (line in Coconut source)

                return ["WITHLABELS",]  #363 (line in Coconut source)

        if not _coconut_match_check_5:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, TsSelectedLabels):  #364 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is TsSelectedLabels and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, TsSelectedLabels, 'TsSelectedLabels', 1)  #364 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_match_temp_57[0]  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_5 = True  #364 (line in Coconut source)
            if _coconut_match_check_5:  #364 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #364 (line in Coconut source)

                return ["SELECTED_LABELS", *labels]  #364 (line in Coconut source)



        if _coconut_match_check_5 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tsLabelSelectionToArgs', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




def _tsMGetOptsToArgs(opts: TsMGetOpts) -> T.List[T.Any]:  #367 (line in Coconut source)
    return [  #368 (line in Coconut source)
        *flag(opts.tsMGetLatest, "LATEST"),  #369 (line in Coconut source)
        *maybe([], _tsLabelSelectionToArgs, opts.tsMGetLabels)]  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsMGetOptsToArgs)  #367 (line in Coconut source)


def _tsGroupByReduceToArgs(opts: TsGroupByReduce) -> T.List[T.Any]:  #374 (line in Coconut source)
    return ["GROUPBY", opts.tsGroupByLabel, "REDUCE", opts.tsGroupByReducer]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsGroupByReduceToArgs)  #374 (line in Coconut source)


def _tsMRangeOptsToArgs(opts: TsMRangeOpts) -> T.List[T.Any]:  #378 (line in Coconut source)
    return [  #379 (line in Coconut source)
        *flag(opts.tsMRangeLatest, "LATEST"),  #380 (line in Coconut source)
        *flag(bool(opts.tsMRangeFilterByTs), "FILTER_BY_TS"),  #381 (line in Coconut source)
        *opts.tsMRangeFilterByTs,  #382 (line in Coconut source)
        *pair(opts.tsMRangeFilterByValue, "FILTER_BY_VALUE"),  #383 (line in Coconut source)
        *maybe([], _tsLabelSelectionToArgs, opts.tsMRangeLabels),  #384 (line in Coconut source)
        *option(opts.tsMRangeCount, "COUNT"),  #385 (line in Coconut source)
        *maybe([], _tsAggregationToArgs, opts.tsMRangeAggregation),  #386 (line in Coconut source)
        *maybe([], _tsGroupByReduceToArgs, opts.tsMRangeGroupByReduce)]  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tsMRangeOptsToArgs)  #378 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def tsAddOpts(  #391 (line in Coconut source)
    key: ByteString,  #392 (line in Coconut source)
    timestamp: ByteString,  #393 (line in Coconut source)
    value: float,  #394 (line in Coconut source)
    opts: TsAddOpts  #395 (line in Coconut source)
    ) -> Returning[int]:  #396 (line in Coconut source)
    """
    tsAddOpts :: RedisCtx m f => ByteString -> ByteString -> Double -> TsAddOpts -> m (f Integer)
    -- appends a sample to a time series
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["TS.ADD", key, timestamp, value, *_tsAddOptsToArgs(opts)])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsAddOpts)  #391 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def tsAdd(key: ByteString, timestamp: ByteString, value: float) -> Returning[int]:  #404 (line in Coconut source)
    """
    tsAdd :: RedisCtx m f => ByteString -> ByteString -> Double -> m (f Integer)
    -- appends a sample to a time series
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(tsAddOpts)(key, timestamp, value, defaultTsAddOpts)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsAdd)  #404 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def tsAlter(key: ByteString, opts: TsAlterOpts) -> Returning[Status]:  #412 (line in Coconut source)
    """
    tsAlter :: RedisCtx m f => ByteString -> TsAlterOpts -> m (f Status)
    -- update the retention, chunk size, duplicate policy, and labels of an
    --  existing time series
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TS.ALTER", key, *_tsAlterOptsToArgs(opts)])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsAlter)  #412 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def tsCreateOpts(key: ByteString, opts: TsCreateOpts) -> Returning[Status]:  #421 (line in Coconut source)
    """
    tsCreateOpts :: RedisCtx m f => ByteString -> TsCreateOpts -> m (f Status)
    -- create a new time series
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TS.CREATE", key, *_tsCreateOptsToArgs(opts)])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsCreateOpts)  #421 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def tsCreate(key: ByteString) -> Returning[Status]:  #429 (line in Coconut source)
    """
    tsCreate :: RedisCtx m f => ByteString -> m (f Status)
    -- create a new time series
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(tsCreateOpts)(key, defaultTsCreateOpts)  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsCreate)  #429 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def tsCreaterule(  #437 (line in Coconut source)
    source: ByteString,  #438 (line in Coconut source)
    destination: ByteString,  #439 (line in Coconut source)
    aggregator: TsAggregator,  #440 (line in Coconut source)
    bucketDuration: int  #441 (line in Coconut source)
    ) -> Returning[Status]:  #442 (line in Coconut source)
    """
    tsCreaterule :: RedisCtx m f => ByteString -> ByteString -> TsAggregator -> Integer -> m (f Status)
    -- create a compaction rule
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #447 (line in Coconut source)
        Status, [  #448 (line in Coconut source)
            "TS.CREATERULE",  #450 (line in Coconut source)
            source,  #451 (line in Coconut source)
            destination,  #452 (line in Coconut source)
            "AGGREGATION",  #453 (line in Coconut source)
            aggregator,  #454 (line in Coconut source)
            bucketDuration])  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsCreaterule)  #437 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def tsCreateruleAlign(  #460 (line in Coconut source)
    source: ByteString,  #461 (line in Coconut source)
    destination: ByteString,  #462 (line in Coconut source)
    aggregator: TsAggregator,  #463 (line in Coconut source)
    bucketDuration: int,  #464 (line in Coconut source)
    alignTimestamp: int  #465 (line in Coconut source)
    ) -> Returning[Status]:  #466 (line in Coconut source)
    """
    tsCreateruleAlign :: RedisCtx m f => ByteString -> ByteString -> TsAggregator -> Integer ->
        Integer -> m (f Status)
    -- create a compaction rule with an aligned bucket timestamp
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #472 (line in Coconut source)
        Status, [  #473 (line in Coconut source)
            "TS.CREATERULE",  #475 (line in Coconut source)
            source,  #476 (line in Coconut source)
            destination,  #477 (line in Coconut source)
            "AGGREGATION",  #478 (line in Coconut source)
            aggregator,  #479 (line in Coconut source)
            bucketDuration,  #480 (line in Coconut source)
            alignTimestamp])  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsCreateruleAlign)  #460 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def tsDecrbyOpts(key: ByteString, value: float, opts: TsIncrByOpts) -> Returning[int]:  #486 (line in Coconut source)
    """
    tsDecrbyOpts :: RedisCtx m f => ByteString -> Double -> TsIncrByOpts -> m (f Integer)
    -- decrease the value of the sample with the maximum timestamp, or create a new
    --  sample with a decremented value
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["TS.DECRBY", key, value, *_tsIncrByOptsToArgs(opts)])  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsDecrbyOpts)  #486 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def tsDecrby(key: ByteString, value: float) -> Returning[int]:  #495 (line in Coconut source)
    """
    tsDecrby :: RedisCtx m f => ByteString -> Double -> m (f Integer)
    -- decrease the value of the sample with the maximum timestamp, or create a new
    --  sample with a decremented value
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(tsDecrbyOpts)(key, value, defaultTsIncrByOpts)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsDecrby)  #495 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def tsDel(key: ByteString, fromTimestamp: int, toTimestamp: int) -> Returning[int]:  #504 (line in Coconut source)
    """
    tsDel :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f Integer)
    -- delete all samples between two timestamps for a given time series
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["TS.DEL", key, fromTimestamp, toTimestamp])  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsDel)  #504 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def tsDelrule(source: ByteString, destination: ByteString) -> Returning[Status]:  #512 (line in Coconut source)
    """
    tsDelrule :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- delete a compaction rule
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["TS.DELRULE", source, destination])  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsDelrule)  #512 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def tsGetOpts(key: ByteString, opts: TsGetOpts) -> Returning[Maybe[TsSample]]:  #520 (line in Coconut source)
    """
    tsGetOpts :: RedisCtx m f => ByteString -> TsGetOpts -> m (f (Maybe TsSample))
    -- get the sample with the highest timestamp from a given time series
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[TsSample], ["TS.GET", key, *flag(opts.tsGetLatest, "LATEST")])  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsGetOpts)  #520 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def tsGet(key: ByteString) -> Returning[Maybe[TsSample]]:  #528 (line in Coconut source)
    """
    tsGet :: RedisCtx m f => ByteString -> m (f (Maybe TsSample))
    -- get the sample with the highest timestamp from a given time series
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(tsGetOpts)(key, defaultTsGetOpts)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsGet)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def tsIncrbyOpts(key: ByteString, value: float, opts: TsIncrByOpts) -> Returning[int]:  #536 (line in Coconut source)
    """
    tsIncrbyOpts :: RedisCtx m f => ByteString -> Double -> TsIncrByOpts -> m (f Integer)
    -- increase the value of the sample with the maximum timestamp, or create a new
    --  sample with an incremented value
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["TS.INCRBY", key, value, *_tsIncrByOptsToArgs(opts)])  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsIncrbyOpts)  #536 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def tsIncrby(key: ByteString, value: float) -> Returning[int]:  #545 (line in Coconut source)
    """
    tsIncrby :: RedisCtx m f => ByteString -> Double -> m (f Integer)
    -- increase the value of the sample with the maximum timestamp, or create a new
    --  sample with an incremented value
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(tsIncrbyOpts)(key, value, defaultTsIncrByOpts)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsIncrby)  #545 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def tsInfoOpts(key: ByteString, infoOpts: TsInfoOpts) -> Returning[Reply]:  #554 (line in Coconut source)
    """
    tsInfoOpts :: RedisCtx m f => ByteString -> TsInfoOpts -> m (f Reply)
    -- returns information and statistics for a time series
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["TS.INFO", key, *flag(infoOpts == TsInfoDebug(), "DEBUG")])  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsInfoOpts)  #554 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def tsInfo(key: ByteString) -> Returning[Reply]:  #562 (line in Coconut source)
    """
    tsInfo :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns information and statistics for a time series
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(tsInfoOpts)(key, TsInfoDefault())  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsInfo)  #562 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def tsMadd(triples: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString, float])]) -> Returning[_coconut.typing.Sequence[int]]:  #570 (line in Coconut source)
    """
    tsMadd :: RedisCtx m f => NonEmpty (ByteString, ByteString, Double) -> m (f [Integer])
    -- append new samples to one or more time series
    """  #574 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #575 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], ["TS.MADD", *flatten(triples)])  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMadd)  #570 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def tsMgetOpts(filters: _coconut.typing.Sequence[ByteString], opts: TsMGetOpts) -> Returning[Reply]:  #578 (line in Coconut source)
    """
    tsMgetOpts :: RedisCtx m f => NonEmpty ByteString -> TsMGetOpts -> m (f Reply)
    -- get the sample with the highest timestamp from each time series matching a
    --  specific filter
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["TS.MGET", *_tsMGetOptsToArgs(opts), "FILTER", *filters])  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMgetOpts)  #578 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def tsMget(filters: _coconut.typing.Sequence[ByteString]) -> Returning[Reply]:  #587 (line in Coconut source)
    """
    tsMget :: RedisCtx m f => NonEmpty ByteString -> m (f Reply)
    -- get the sample with the highest timestamp from each time series matching a
    --  specific filter
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(tsMgetOpts)(filters, defaultTsMGetOpts)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMget)  #587 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def tsMrangeOpts(  #596 (line in Coconut source)
    fromTimestamp: ByteString,  #597 (line in Coconut source)
    toTimestamp: ByteString,  #598 (line in Coconut source)
    filters: _coconut.typing.Sequence[ByteString],  #599 (line in Coconut source)
    opts: TsMRangeOpts  #600 (line in Coconut source)
    ) -> Returning[Reply]:  #601 (line in Coconut source)
    """
    tsMrangeOpts :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString -> TsMRangeOpts
        -> m (f Reply)
    -- query a range across multiple time series by filters in forward direction
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #607 (line in Coconut source)
        Reply, [  #608 (line in Coconut source)
            "TS.MRANGE",  #610 (line in Coconut source)
            fromTimestamp,  #611 (line in Coconut source)
            toTimestamp,  #612 (line in Coconut source)
            *_tsMRangeOptsToArgs(opts),  #613 (line in Coconut source)
            "FILTER",  #614 (line in Coconut source)
            *filters])  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMrangeOpts)  #596 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def tsMrange(  #620 (line in Coconut source)
    fromTimestamp: ByteString,  #621 (line in Coconut source)
    toTimestamp: ByteString,  #622 (line in Coconut source)
    filters: _coconut.typing.Sequence[ByteString]  #623 (line in Coconut source)
    ) -> Returning[Reply]:  #624 (line in Coconut source)
    """
    tsMrange :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString -> m (f Reply)
    -- query a range across multiple time series by filters in forward direction
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(tsMrangeOpts)(fromTimestamp, toTimestamp, filters, defaultTsMRangeOpts)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMrange)  #620 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def tsMrevrangeOpts(  #632 (line in Coconut source)
    fromTimestamp: ByteString,  #633 (line in Coconut source)
    toTimestamp: ByteString,  #634 (line in Coconut source)
    filters: _coconut.typing.Sequence[ByteString],  #635 (line in Coconut source)
    opts: TsMRangeOpts  #636 (line in Coconut source)
    ) -> Returning[Reply]:  #637 (line in Coconut source)
    """
    tsMrevrangeOpts :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString ->
        TsMRangeOpts -> m (f Reply)
    -- query a range across multiple time series by filters in reverse direction
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #643 (line in Coconut source)
        Reply, [  #644 (line in Coconut source)
            "TS.MREVRANGE",  #646 (line in Coconut source)
            fromTimestamp,  #647 (line in Coconut source)
            toTimestamp,  #648 (line in Coconut source)
            *_tsMRangeOptsToArgs(opts),  #649 (line in Coconut source)
            "FILTER",  #650 (line in Coconut source)
            *filters])  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMrevrangeOpts)  #632 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def tsMrevrange(  #656 (line in Coconut source)
    fromTimestamp: ByteString,  #657 (line in Coconut source)
    toTimestamp: ByteString,  #658 (line in Coconut source)
    filters: _coconut.typing.Sequence[ByteString]  #659 (line in Coconut source)
    ) -> Returning[Reply]:  #660 (line in Coconut source)
    """
    tsMrevrange :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString -> m (f Reply)
    -- query a range across multiple time series by filters in reverse direction
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(tsMrevrangeOpts)(fromTimestamp, toTimestamp, filters, defaultTsMRangeOpts)  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsMrevrange)  #656 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def tsQueryindex(filters: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bytes]]:  #668 (line in Coconut source)
    """
    tsQueryindex :: RedisCtx m f => NonEmpty ByteString -> m (f [ByteString])
    -- get all time series keys matching a filter list
    """  #672 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #673 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_1], ["TS.QUERYINDEX", *filters])  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsQueryindex)  #668 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def tsRangeOpts(  #676 (line in Coconut source)
    key: ByteString,  #677 (line in Coconut source)
    fromTimestamp: ByteString,  #678 (line in Coconut source)
    toTimestamp: ByteString,  #679 (line in Coconut source)
    opts: TsRangeOpts  #680 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[TsSample]]:  #681 (line in Coconut source)
    """
    tsRangeOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> TsRangeOpts -> m (f [TsSample])
    -- query a range in forward direction
    """  #685 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[TsSample]  #686 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[TsSample]', _coconut_type_expr_2],  #686 (line in Coconut source)
        ["TS.RANGE", key, fromTimestamp, toTimestamp, *_tsRangeOptsToArgs(opts)])  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsRangeOpts)  #676 (line in Coconut source)


@_coconut_tco  #692 (line in Coconut source)
def tsRange(  #692 (line in Coconut source)
    key: ByteString,  #693 (line in Coconut source)
    fromTimestamp: ByteString,  #694 (line in Coconut source)
    toTimestamp: ByteString  #695 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[TsSample]]:  #696 (line in Coconut source)
    """
    tsRange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f [TsSample])
    -- query a range in forward direction
    """  #700 (line in Coconut source)
    return _coconut_tail_call_of(tsRangeOpts)(key, fromTimestamp, toTimestamp, defaultTsRangeOpts)  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsRange)  #692 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def tsRevrangeOpts(  #704 (line in Coconut source)
    key: ByteString,  #705 (line in Coconut source)
    fromTimestamp: ByteString,  #706 (line in Coconut source)
    toTimestamp: ByteString,  #707 (line in Coconut source)
    opts: TsRangeOpts  #708 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[TsSample]]:  #709 (line in Coconut source)
    """
    tsRevrangeOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> TsRangeOpts -> m (f
        [TsSample])
    -- query a range in reverse direction
    """  #714 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[TsSample]  #715 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[TsSample]', _coconut_type_expr_3],  #715 (line in Coconut source)
        ["TS.REVRANGE", key, fromTimestamp, toTimestamp, *_tsRangeOptsToArgs(opts)])  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsRevrangeOpts)  #704 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def tsRevrange(  #721 (line in Coconut source)
    key: ByteString,  #722 (line in Coconut source)
    fromTimestamp: ByteString,  #723 (line in Coconut source)
    toTimestamp: ByteString  #724 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[TsSample]]:  #725 (line in Coconut source)
    """
    tsRevrange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f [TsSample])
    -- query a range in reverse direction
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(tsRevrangeOpts)(key, fromTimestamp, toTimestamp, defaultTsRangeOpts)  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsRevrange)  #721 (line in Coconut source)


__all__ = [  #733 (line in Coconut source)
    "TsSample",  #734 (line in Coconut source)
    "TsEncoding",  #735 (line in Coconut source)
    "TsUncompressed",  #736 (line in Coconut source)
    "TsCompressed",  #737 (line in Coconut source)
    "TsDuplicatePolicy",  #738 (line in Coconut source)
    "TsDuplicateBlock",  #739 (line in Coconut source)
    "TsDuplicateFirst",  #740 (line in Coconut source)
    "TsDuplicateLast",  #741 (line in Coconut source)
    "TsDuplicateMin",  #742 (line in Coconut source)
    "TsDuplicateMax",  #743 (line in Coconut source)
    "TsDuplicateSum",  #744 (line in Coconut source)
    "TsIgnore",  #745 (line in Coconut source)
    "TsCreateOpts",  #746 (line in Coconut source)
    "defaultTsCreateOpts",  #747 (line in Coconut source)
    "TsAlterOpts",  #748 (line in Coconut source)
    "defaultTsAlterOpts",  #749 (line in Coconut source)
    "TsAddOpts",  #750 (line in Coconut source)
    "defaultTsAddOpts",  #751 (line in Coconut source)
    "TsIncrByOpts",  #752 (line in Coconut source)
    "defaultTsIncrByOpts",  #753 (line in Coconut source)
    "TsGetOpts",  #754 (line in Coconut source)
    "defaultTsGetOpts",  #755 (line in Coconut source)
    "TsAggregator",  #756 (line in Coconut source)
    "TsAggAvg",  #757 (line in Coconut source)
    "TsAggFirst",  #758 (line in Coconut source)
    "TsAggLast",  #759 (line in Coconut source)
    "TsAggMin",  #760 (line in Coconut source)
    "TsAggMax",  #761 (line in Coconut source)
    "TsAggSum",  #762 (line in Coconut source)
    "TsAggRange",  #763 (line in Coconut source)
    "TsAggCount",  #764 (line in Coconut source)
    "TsAggStdP",  #765 (line in Coconut source)
    "TsAggStdS",  #766 (line in Coconut source)
    "TsAggVarP",  #767 (line in Coconut source)
    "TsAggVarS",  #768 (line in Coconut source)
    "TsAggTwa",  #769 (line in Coconut source)
    "TsAggCountNaN",  #770 (line in Coconut source)
    "TsAggCountAll",  #771 (line in Coconut source)
    "TsAggregators",  #772 (line in Coconut source)
    "TsBucketTimestamp",  #773 (line in Coconut source)
    "TsBucketStart",  #774 (line in Coconut source)
    "TsBucketEnd",  #775 (line in Coconut source)
    "TsBucketMid",  #776 (line in Coconut source)
    "TsAggregationOpts",  #777 (line in Coconut source)
    "TsRangeOpts",  #778 (line in Coconut source)
    "defaultTsRangeOpts",  #779 (line in Coconut source)
    "TsLabelSelection",  #780 (line in Coconut source)
    "TsWithLabels",  #781 (line in Coconut source)
    "TsSelectedLabels",  #782 (line in Coconut source)
    "TsGroupByReduce",  #783 (line in Coconut source)
    "TsMGetOpts",  #784 (line in Coconut source)
    "defaultTsMGetOpts",  #785 (line in Coconut source)
    "TsMRangeOpts",  #786 (line in Coconut source)
    "defaultTsMRangeOpts",  #787 (line in Coconut source)
    "TsInfoOpts",  #788 (line in Coconut source)
    "TsInfoDefault",  #789 (line in Coconut source)
    "TsInfoDebug",  #790 (line in Coconut source)
    "tsAddOpts",  #791 (line in Coconut source)
    "tsAdd",  #792 (line in Coconut source)
    "tsAlter",  #793 (line in Coconut source)
    "tsCreateOpts",  #794 (line in Coconut source)
    "tsCreate",  #795 (line in Coconut source)
    "tsCreaterule",  #796 (line in Coconut source)
    "tsCreateruleAlign",  #797 (line in Coconut source)
    "tsDecrbyOpts",  #798 (line in Coconut source)
    "tsDecrby",  #799 (line in Coconut source)
    "tsDel",  #800 (line in Coconut source)
    "tsDelrule",  #801 (line in Coconut source)
    "tsGetOpts",  #802 (line in Coconut source)
    "tsGet",  #803 (line in Coconut source)
    "tsIncrbyOpts",  #804 (line in Coconut source)
    "tsIncrby",  #805 (line in Coconut source)
    "tsInfoOpts",  #806 (line in Coconut source)
    "tsInfo",  #807 (line in Coconut source)
    "tsMadd",  #808 (line in Coconut source)
    "tsMgetOpts",  #809 (line in Coconut source)
    "tsMget",  #810 (line in Coconut source)
    "tsMrangeOpts",  #811 (line in Coconut source)
    "tsMrange",  #812 (line in Coconut source)
    "tsMrevrangeOpts",  #813 (line in Coconut source)
    "tsMrevrange",  #814 (line in Coconut source)
    "tsQueryindex",  #815 (line in Coconut source)
    "tsRangeOpts",  #816 (line in Coconut source)
    "tsRange",  #817 (line in Coconut source)
    "tsRevrangeOpts",  #818 (line in Coconut source)
    "tsRevrange"]  #819 (line in Coconut source)
