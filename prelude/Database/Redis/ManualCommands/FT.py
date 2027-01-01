#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2c95f6a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/FT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.FT: indexes, and searching and aggregating with
them.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Commands.Geo import GeoUnit  #9 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import SortOrder  #10 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #11 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #12 (line in Coconut source)
from prelude.Database.Redis.Types import pair  #13 (line in Coconut source)
from prelude.Database.Redis.Types import counted  #13 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #13 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #13 (line in Coconut source)
from prelude.Database.Redis.Types import option  #13 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #13 (line in Coconut source)


class _coconut_union_FTOn(_coconut.union_base):  #16 (line in Coconut source)
    """
    data FTOn = FTOnHash | FTOnJson
    """  #19 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTOnHash], _coconut.typing.Type[FTOnJson]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTOn]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('FTOnHash', 'FTOnJson')  #16 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __encode__(self: FTOn) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
                if _coconut.isinstance(self, FTOnHash) or _coconut.isinstance(self, FTOnJson):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #24 (line in Coconut source)
            if _coconut.isinstance(self, FTOnHash):  #26 (line in Coconut source)
                return b"HASH"  #26 (line in Coconut source)
            if _coconut.isinstance(self, FTOnJson):  #27 (line in Coconut source)
                return b"JSON"  #27 (line in Coconut source)


            raise _coconut.NotImplementedError  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #24 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FTOnHash):  #26 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FTOnHash and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, FTOnHash, 'FTOnHash', 0)  #26 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)

                    return b"HASH"  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FTOnJson):  #27 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FTOnJson and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, FTOnJson, 'FTOnJson', 0)  #27 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)

                    return b"JSON"  #27 (line in Coconut source)



            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTOn = _coconut.class_named(_coconut_py_str('FTOn'))(_coconut_union_FTOn)  #16 (line in Coconut source)
class FTOnHash(_coconut_union_FTOn, _coconut.collections.namedtuple("FTOnHash", ()), _coconut.union_variant):  #20 (line in Coconut source)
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

class FTOnJson(_coconut_union_FTOn, _coconut.collections.namedtuple("FTOnJson", ()), _coconut.union_variant):  #21 (line in Coconut source)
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


if TYPE_CHECKING:  #16 (line in Coconut source)
    FTOn: _coconut.typing.TypeAlias = FTOnHash | FTOnJson  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_FTOn.__union_variants__ = (FTOnHash, FTOnJson)  #16 (line in Coconut source)
    _coconut_union_FTOn.__union__ = _coconut_union_FTOn  #16 (line in Coconut source)
    FTOn = _coconut_union_FTOn  #16 (line in Coconut source)

class _coconut_union_FTIndexAllMode(_coconut.union_base):  #30 (line in Coconut source)
    """
    data FTIndexAllMode = FTIndexAllEnable | FTIndexAllDisable
    """  #33 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTIndexAllEnable], _coconut.typing.Type[FTIndexAllDisable]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTIndexAllMode]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('FTIndexAllEnable', 'FTIndexAllDisable')  #30 (line in Coconut source)

    if TYPE_CHECKING:  #38 (line in Coconut source)
        def __encode__(self: FTIndexAllMode) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #38 (line in Coconut source)
                if _coconut.isinstance(self, FTIndexAllEnable) or _coconut.isinstance(self, FTIndexAllDisable):  #38 (line in Coconut source)
                    pass  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #38 (line in Coconut source)
            if _coconut.isinstance(self, FTIndexAllEnable):  #40 (line in Coconut source)
                return b"ENABLE"  #40 (line in Coconut source)
            if _coconut.isinstance(self, FTIndexAllDisable):  #41 (line in Coconut source)
                return b"DISABLE"  #41 (line in Coconut source)


            raise _coconut.NotImplementedError  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #38 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            if not _coconut_match_check_1:  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, FTIndexAllEnable):  #40 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FTIndexAllEnable and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, FTIndexAllEnable, 'FTIndexAllEnable', 0)  #40 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_1 = True  #40 (line in Coconut source)
                if _coconut_match_check_1:  #40 (line in Coconut source)

                    return b"ENABLE"  #40 (line in Coconut source)

            if not _coconut_match_check_1:  #41 (line in Coconut source)
                if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, FTIndexAllDisable):  #41 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FTIndexAllDisable and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, FTIndexAllDisable, 'FTIndexAllDisable', 0)  #41 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)

                    return b"DISABLE"  #41 (line in Coconut source)



            if _coconut_match_check_1 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTIndexAllMode = _coconut.class_named(_coconut_py_str('FTIndexAllMode'))(_coconut_union_FTIndexAllMode)  #30 (line in Coconut source)
class FTIndexAllEnable(_coconut_union_FTIndexAllMode, _coconut.collections.namedtuple("FTIndexAllEnable", ()), _coconut.union_variant):  #34 (line in Coconut source)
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

class FTIndexAllDisable(_coconut_union_FTIndexAllMode, _coconut.collections.namedtuple("FTIndexAllDisable", ()), _coconut.union_variant):  #35 (line in Coconut source)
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


if TYPE_CHECKING:  #30 (line in Coconut source)
    FTIndexAllMode: _coconut.typing.TypeAlias = FTIndexAllEnable | FTIndexAllDisable  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_FTIndexAllMode.__union_variants__ = (FTIndexAllEnable, FTIndexAllDisable)  #30 (line in Coconut source)
    _coconut_union_FTIndexAllMode.__union__ = _coconut_union_FTIndexAllMode  #30 (line in Coconut source)
    FTIndexAllMode = _coconut_union_FTIndexAllMode  #30 (line in Coconut source)

class _coconut_union_FTFieldIdentifier(_coconut.union_base):  #44 (line in Coconut source)
    """
    data FTFieldIdentifier = FTFieldName ByteString | FTFieldNameAs ByteString
        ByteString
    """  #48 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTFieldName], _coconut.typing.Type[FTFieldNameAs]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTFieldIdentifier]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('FTFieldName', 'FTFieldNameAs')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTFieldIdentifier = _coconut.class_named(_coconut_py_str('FTFieldIdentifier'))(_coconut_union_FTFieldIdentifier)  #44 (line in Coconut source)
class FTFieldName(_coconut_union_FTFieldIdentifier, _coconut.NamedTuple("FTFieldName", [("name", 'ByteString')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('name',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        name: ByteString  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #49 (line in Coconut source)
class FTFieldNameAs(_coconut_union_FTFieldIdentifier, _coconut.NamedTuple("FTFieldNameAs", [("name", 'ByteString'), ("alias", 'ByteString')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('name', 'alias')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        name: ByteString  #50 (line in Coconut source)
        alias: ByteString  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, alias,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'alias'))  #50 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    FTFieldIdentifier: _coconut.typing.TypeAlias = FTFieldName | FTFieldNameAs  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_FTFieldIdentifier.__union_variants__ = (FTFieldName, FTFieldNameAs)  #44 (line in Coconut source)
    _coconut_union_FTFieldIdentifier.__union__ = _coconut_union_FTFieldIdentifier  #44 (line in Coconut source)
    FTFieldIdentifier = _coconut_union_FTFieldIdentifier  #44 (line in Coconut source)

class _coconut_union_FTSortable(_coconut.union_base):  #53 (line in Coconut source)
    """
    data FTSortable = FTSortable | FTSortableUnf
    -- (Haskell's FTSortable constructor is FTSortableNormalized here)
    """  #57 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSortableNormalized], _coconut.typing.Type[FTSortableUnf]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSortable]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('FTSortableNormalized', 'FTSortableUnf')  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSortable = _coconut.class_named(_coconut_py_str('FTSortable'))(_coconut_union_FTSortable)  #53 (line in Coconut source)
class FTSortableNormalized(_coconut_union_FTSortable, _coconut.collections.namedtuple("FTSortableNormalized", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class FTSortableUnf(_coconut_union_FTSortable, _coconut.collections.namedtuple("FTSortableUnf", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)



if TYPE_CHECKING:  #53 (line in Coconut source)
    FTSortable: _coconut.typing.TypeAlias = FTSortableNormalized | FTSortableUnf  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_FTSortable.__union_variants__ = (FTSortableNormalized, FTSortableUnf)  #53 (line in Coconut source)
    _coconut_union_FTSortable.__union__ = _coconut_union_FTSortable  #53 (line in Coconut source)
    FTSortable = _coconut_union_FTSortable  #53 (line in Coconut source)

class FTCommonFieldOpts(_coconut.NamedTuple("FTCommonFieldOpts", [("ftCommonFieldWithSuffixTrie", 'bool'), ("ftCommonFieldIndexEmpty", 'bool'), ("ftCommonFieldIndexMissing", 'bool'), ("ftCommonFieldSortable", 'Maybe[FTSortable]'), ("ftCommonFieldNoIndex", 'bool')])):  #62 (line in Coconut source)
    """
    data FTCommonFieldOpts = FTCommonFieldOpts {..}
    """  #71 (line in Coconut source)


    #: defaultFTCommonFieldOpts :: FTCommonFieldOpts
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('ftCommonFieldWithSuffixTrie', 'ftCommonFieldIndexEmpty', 'ftCommonFieldIndexMissing', 'ftCommonFieldSortable', 'ftCommonFieldNoIndex')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        ftCommonFieldWithSuffixTrie: bool  #62 (line in Coconut source)
        ftCommonFieldIndexEmpty: bool  #62 (line in Coconut source)
        ftCommonFieldIndexMissing: bool  #62 (line in Coconut source)
        ftCommonFieldSortable: Maybe[FTSortable]  #62 (line in Coconut source)
        ftCommonFieldNoIndex: bool  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftCommonFieldWithSuffixTrie, ftCommonFieldIndexEmpty, ftCommonFieldIndexMissing, ftCommonFieldSortable, ftCommonFieldNoIndex,) = _coconut.data_field_getters(5)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    def __new__(cls,  #62 (line in Coconut source)
        ftCommonFieldWithSuffixTrie: bool=False,  #63 (line in Coconut source)
        ftCommonFieldIndexEmpty: bool=False,  #64 (line in Coconut source)
        ftCommonFieldIndexMissing: bool=False,  #65 (line in Coconut source)
        ftCommonFieldSortable: Maybe[FTSortable]=nothing,  #66 (line in Coconut source)
        ftCommonFieldNoIndex: bool=False):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftCommonFieldWithSuffixTrie, ftCommonFieldIndexEmpty, ftCommonFieldIndexMissing, ftCommonFieldSortable, ftCommonFieldNoIndex))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #62 (line in Coconut source)
        _field_defaults = {"ftCommonFieldWithSuffixTrie": __new__.__defaults__[0], "ftCommonFieldIndexEmpty": __new__.__defaults__[1], "ftCommonFieldIndexMissing": __new__.__defaults__[2], "ftCommonFieldSortable": __new__.__defaults__[3], "ftCommonFieldNoIndex": __new__.__defaults__[4]}  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftCommonFieldWithSuffixTrie', 'ftCommonFieldIndexEmpty', 'ftCommonFieldIndexMissing', 'ftCommonFieldSortable', 'ftCommonFieldNoIndex'))  #62 (line in Coconut source)

defaultFTCommonFieldOpts: FTCommonFieldOpts = FTCommonFieldOpts()  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


class FTTextFieldOpts(_coconut.NamedTuple("FTTextFieldOpts", [("ftTextFieldWeight", 'Maybe[float]'), ("ftTextFieldNoStem", 'bool'), ("ftTextFieldPhonetic", 'Maybe[ByteString]'), ("ftTextFieldCommonOpts", 'FTCommonFieldOpts')])):  #78 (line in Coconut source)
    """
    data FTTextFieldOpts = FTTextFieldOpts {..}
    """  #86 (line in Coconut source)


    #: defaultFTTextFieldOpts :: FTTextFieldOpts
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('ftTextFieldWeight', 'ftTextFieldNoStem', 'ftTextFieldPhonetic', 'ftTextFieldCommonOpts')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        ftTextFieldWeight: Maybe[float]  #78 (line in Coconut source)
        ftTextFieldNoStem: bool  #78 (line in Coconut source)
        ftTextFieldPhonetic: Maybe[ByteString]  #78 (line in Coconut source)
        ftTextFieldCommonOpts: FTCommonFieldOpts  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftTextFieldWeight, ftTextFieldNoStem, ftTextFieldPhonetic, ftTextFieldCommonOpts,) = _coconut.data_field_getters(4)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        ftTextFieldWeight: Maybe[float]=nothing,  #79 (line in Coconut source)
        ftTextFieldNoStem: bool=False,  #80 (line in Coconut source)
        ftTextFieldPhonetic: Maybe[ByteString]=nothing,  #81 (line in Coconut source)
        ftTextFieldCommonOpts: FTCommonFieldOpts=defaultFTCommonFieldOpts):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftTextFieldWeight, ftTextFieldNoStem, ftTextFieldPhonetic, ftTextFieldCommonOpts))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #78 (line in Coconut source)
        _field_defaults = {"ftTextFieldWeight": __new__.__defaults__[0], "ftTextFieldNoStem": __new__.__defaults__[1], "ftTextFieldPhonetic": __new__.__defaults__[2], "ftTextFieldCommonOpts": __new__.__defaults__[3]}  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftTextFieldWeight', 'ftTextFieldNoStem', 'ftTextFieldPhonetic', 'ftTextFieldCommonOpts'))  #78 (line in Coconut source)

defaultFTTextFieldOpts: FTTextFieldOpts = FTTextFieldOpts()  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


class FTTagFieldOpts(_coconut.NamedTuple("FTTagFieldOpts", [("ftTagFieldSeparator", 'Maybe[ByteString]'), ("ftTagFieldCaseSensitive", 'bool'), ("ftTagFieldCommonOpts", 'FTCommonFieldOpts')])):  #93 (line in Coconut source)
    """
    data FTTagFieldOpts = FTTagFieldOpts {..}
    """  #100 (line in Coconut source)


    #: defaultFTTagFieldOpts :: FTTagFieldOpts
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('ftTagFieldSeparator', 'ftTagFieldCaseSensitive', 'ftTagFieldCommonOpts')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        ftTagFieldSeparator: Maybe[ByteString]  #93 (line in Coconut source)
        ftTagFieldCaseSensitive: bool  #93 (line in Coconut source)
        ftTagFieldCommonOpts: FTCommonFieldOpts  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftTagFieldSeparator, ftTagFieldCaseSensitive, ftTagFieldCommonOpts,) = _coconut.data_field_getters(3)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    def __new__(cls,  #93 (line in Coconut source)
        ftTagFieldSeparator: Maybe[ByteString]=nothing,  #94 (line in Coconut source)
        ftTagFieldCaseSensitive: bool=False,  #95 (line in Coconut source)
        ftTagFieldCommonOpts: FTCommonFieldOpts=defaultFTCommonFieldOpts):  #96 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftTagFieldSeparator, ftTagFieldCaseSensitive, ftTagFieldCommonOpts))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #93 (line in Coconut source)
        _field_defaults = {"ftTagFieldSeparator": __new__.__defaults__[0], "ftTagFieldCaseSensitive": __new__.__defaults__[1], "ftTagFieldCommonOpts": __new__.__defaults__[2]}  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftTagFieldSeparator', 'ftTagFieldCaseSensitive', 'ftTagFieldCommonOpts'))  #93 (line in Coconut source)

defaultFTTagFieldOpts: FTTagFieldOpts = FTTagFieldOpts()  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


class FTGeoShapeFieldOpts(_coconut.NamedTuple("FTGeoShapeFieldOpts", [("ftGeoShapeFieldCoordSystem", 'Maybe[ByteString]'), ("ftGeoShapeFieldCommonOpts", 'FTCommonFieldOpts')])):  #107 (line in Coconut source)
    """
    data FTGeoShapeFieldOpts = FTGeoShapeFieldOpts {..}
    """  #113 (line in Coconut source)


    #: defaultFTGeoShapeFieldOpts :: FTGeoShapeFieldOpts
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('ftGeoShapeFieldCoordSystem', 'ftGeoShapeFieldCommonOpts')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        ftGeoShapeFieldCoordSystem: Maybe[ByteString]  #107 (line in Coconut source)
        ftGeoShapeFieldCommonOpts: FTCommonFieldOpts  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftGeoShapeFieldCoordSystem, ftGeoShapeFieldCommonOpts,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    def __new__(cls,  #107 (line in Coconut source)
        ftGeoShapeFieldCoordSystem: Maybe[ByteString]=nothing,  #108 (line in Coconut source)
        ftGeoShapeFieldCommonOpts: FTCommonFieldOpts=defaultFTCommonFieldOpts):  #109 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftGeoShapeFieldCoordSystem, ftGeoShapeFieldCommonOpts))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #107 (line in Coconut source)
        _field_defaults = {"ftGeoShapeFieldCoordSystem": __new__.__defaults__[0], "ftGeoShapeFieldCommonOpts": __new__.__defaults__[1]}  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftGeoShapeFieldCoordSystem', 'ftGeoShapeFieldCommonOpts'))  #107 (line in Coconut source)

defaultFTGeoShapeFieldOpts: FTGeoShapeFieldOpts = FTGeoShapeFieldOpts()  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


class FTVectorFieldOpts(_coconut.NamedTuple("FTVectorFieldOpts", [("ftVectorFieldAlgorithm", 'ByteString'), ("ftVectorFieldAttributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]'), ("ftVectorFieldCommonOpts", 'FTCommonFieldOpts')])):  #120 (line in Coconut source)
    """
    data FTVectorFieldOpts = FTVectorFieldOpts {..}
    """  #127 (line in Coconut source)


    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('ftVectorFieldAlgorithm', 'ftVectorFieldAttributes', 'ftVectorFieldCommonOpts')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        ftVectorFieldAlgorithm: ByteString  #120 (line in Coconut source)
        ftVectorFieldAttributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #120 (line in Coconut source)
        ftVectorFieldCommonOpts: FTCommonFieldOpts  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftVectorFieldAlgorithm, ftVectorFieldAttributes, ftVectorFieldCommonOpts,) = _coconut.data_field_getters(3)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftVectorFieldAlgorithm', 'ftVectorFieldAttributes', 'ftVectorFieldCommonOpts'))  #120 (line in Coconut source)

class _coconut_union_FTCreateField(_coconut.union_base):  #130 (line in Coconut source)
    """
    data FTCreateField = FTCreateTextField FTFieldIdentifier FTTextFieldOpts |
        FTCreateTagField FTFieldIdentifier FTTagFieldOpts | FTCreateNumericField
        FTFieldIdentifier FTCommonFieldOpts | FTCreateGeoField FTFieldIdentifier
        FTCommonFieldOpts | FTCreateGeoShapeField FTFieldIdentifier
        FTGeoShapeFieldOpts | FTCreateVectorField FTFieldIdentifier
        FTVectorFieldOpts
    """  #138 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTCreateTextField], _coconut.typing.Type[FTCreateTagField], _coconut.typing.Type[FTCreateNumericField], _coconut.typing.Type[FTCreateGeoField], _coconut.typing.Type[FTCreateGeoShapeField], _coconut.typing.Type[FTCreateVectorField]], ...]]'  #130 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTCreateField]]'  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        _coconut_union_variants = ('FTCreateTextField', 'FTCreateTagField', 'FTCreateNumericField', 'FTCreateGeoField', 'FTCreateGeoShapeField', 'FTCreateVectorField')  #130 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTCreateField = _coconut.class_named(_coconut_py_str('FTCreateField'))(_coconut_union_FTCreateField)  #130 (line in Coconut source)
class FTCreateTextField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateTextField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTTextFieldOpts')]), _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        identifier: FTFieldIdentifier  #139 (line in Coconut source)
        opts: FTTextFieldOpts  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #139 (line in Coconut source)
class FTCreateTagField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateTagField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTTagFieldOpts')]), _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        identifier: FTFieldIdentifier  #140 (line in Coconut source)
        opts: FTTagFieldOpts  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #140 (line in Coconut source)
class FTCreateNumericField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateNumericField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTCommonFieldOpts')]), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        identifier: FTFieldIdentifier  #141 (line in Coconut source)
        opts: FTCommonFieldOpts  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #141 (line in Coconut source)
class FTCreateGeoField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateGeoField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTCommonFieldOpts')]), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        identifier: FTFieldIdentifier  #142 (line in Coconut source)
        opts: FTCommonFieldOpts  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #142 (line in Coconut source)
class FTCreateGeoShapeField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateGeoShapeField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTGeoShapeFieldOpts')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        identifier: FTFieldIdentifier  #143 (line in Coconut source)
        opts: FTGeoShapeFieldOpts  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #143 (line in Coconut source)
class FTCreateVectorField(_coconut_union_FTCreateField, _coconut.NamedTuple("FTCreateVectorField", [("identifier", 'FTFieldIdentifier'), ("opts", 'FTVectorFieldOpts')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('identifier', 'opts')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        identifier: FTFieldIdentifier  #144 (line in Coconut source)
        opts: FTVectorFieldOpts  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, opts,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'opts'))  #144 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    FTCreateField: _coconut.typing.TypeAlias = FTCreateTextField | FTCreateTagField | FTCreateNumericField | FTCreateGeoField | FTCreateGeoShapeField | FTCreateVectorField  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    _coconut_union_FTCreateField.__union_variants__ = (FTCreateTextField, FTCreateTagField, FTCreateNumericField, FTCreateGeoField, FTCreateGeoShapeField, FTCreateVectorField)  #130 (line in Coconut source)
    _coconut_union_FTCreateField.__union__ = _coconut_union_FTCreateField  #130 (line in Coconut source)
    FTCreateField = _coconut_union_FTCreateField  #130 (line in Coconut source)

class FTCreateOpts(_coconut.NamedTuple("FTCreateOpts", [("ftCreateOn", 'Maybe[FTOn]'), ("ftCreateIndexAll", 'Maybe[FTIndexAllMode]'), ("ftCreatePrefixes", '_coconut.typing.Sequence[ByteString]'), ("ftCreateFilter", 'Maybe[ByteString]'), ("ftCreateLanguage", 'Maybe[ByteString]'), ("ftCreateLanguageField", 'Maybe[ByteString]'), ("ftCreateScore", 'Maybe[float]'), ("ftCreateScoreField", 'Maybe[ByteString]'), ("ftCreatePayloadField", 'Maybe[ByteString]'), ("ftCreateMaxTextFields", 'bool'), ("ftCreateTemporarySeconds", 'Maybe[float]'), ("ftCreateNoOffsets", 'bool'), ("ftCreateNoHl", 'bool'), ("ftCreateNoFields", 'bool'), ("ftCreateNoFreqs", 'bool'), ("ftCreateStopwords", 'Maybe[_coconut.typing.Sequence[ByteString]]'), ("ftCreateSkipInitialScan", 'bool')])):  #147 (line in Coconut source)
    """
    data FTCreateOpts = FTCreateOpts {..}
    """  #168 (line in Coconut source)


    #: defaultFTCreateOpts :: FTCreateOpts
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('ftCreateOn', 'ftCreateIndexAll', 'ftCreatePrefixes', 'ftCreateFilter', 'ftCreateLanguage', 'ftCreateLanguageField', 'ftCreateScore', 'ftCreateScoreField', 'ftCreatePayloadField', 'ftCreateMaxTextFields', 'ftCreateTemporarySeconds', 'ftCreateNoOffsets', 'ftCreateNoHl', 'ftCreateNoFields', 'ftCreateNoFreqs', 'ftCreateStopwords', 'ftCreateSkipInitialScan')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        ftCreateOn: Maybe[FTOn]  #147 (line in Coconut source)
        ftCreateIndexAll: Maybe[FTIndexAllMode]  #147 (line in Coconut source)
        ftCreatePrefixes: _coconut.typing.Sequence[ByteString]  #147 (line in Coconut source)
        ftCreateFilter: Maybe[ByteString]  #147 (line in Coconut source)
        ftCreateLanguage: Maybe[ByteString]  #147 (line in Coconut source)
        ftCreateLanguageField: Maybe[ByteString]  #147 (line in Coconut source)
        ftCreateScore: Maybe[float]  #147 (line in Coconut source)
        ftCreateScoreField: Maybe[ByteString]  #147 (line in Coconut source)
        ftCreatePayloadField: Maybe[ByteString]  #147 (line in Coconut source)
        ftCreateMaxTextFields: bool  #147 (line in Coconut source)
        ftCreateTemporarySeconds: Maybe[float]  #147 (line in Coconut source)
        ftCreateNoOffsets: bool  #147 (line in Coconut source)
        ftCreateNoHl: bool  #147 (line in Coconut source)
        ftCreateNoFields: bool  #147 (line in Coconut source)
        ftCreateNoFreqs: bool  #147 (line in Coconut source)
        ftCreateStopwords: Maybe[_coconut.typing.Sequence[ByteString]]  #147 (line in Coconut source)
        ftCreateSkipInitialScan: bool  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftCreateOn, ftCreateIndexAll, ftCreatePrefixes, ftCreateFilter, ftCreateLanguage, ftCreateLanguageField, ftCreateScore, ftCreateScoreField, ftCreatePayloadField, ftCreateMaxTextFields, ftCreateTemporarySeconds, ftCreateNoOffsets, ftCreateNoHl, ftCreateNoFields, ftCreateNoFreqs, ftCreateStopwords, ftCreateSkipInitialScan,) = _coconut.data_field_getters(17)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        ftCreateOn: Maybe[FTOn]=nothing,  #148 (line in Coconut source)
        ftCreateIndexAll: Maybe[FTIndexAllMode]=nothing,  #149 (line in Coconut source)
        ftCreatePrefixes: _coconut.typing.Sequence[ByteString]=[],  #150 (line in Coconut source)
        ftCreateFilter: Maybe[ByteString]=nothing,  #151 (line in Coconut source)
        ftCreateLanguage: Maybe[ByteString]=nothing,  #152 (line in Coconut source)
        ftCreateLanguageField: Maybe[ByteString]=nothing,  #153 (line in Coconut source)
        ftCreateScore: Maybe[float]=nothing,  #154 (line in Coconut source)
        ftCreateScoreField: Maybe[ByteString]=nothing,  #155 (line in Coconut source)
        ftCreatePayloadField: Maybe[ByteString]=nothing,  #156 (line in Coconut source)
        ftCreateMaxTextFields: bool=False,  #157 (line in Coconut source)
        ftCreateTemporarySeconds: Maybe[float]=nothing,  #158 (line in Coconut source)
        ftCreateNoOffsets: bool=False,  #159 (line in Coconut source)
        ftCreateNoHl: bool=False,  #160 (line in Coconut source)
        ftCreateNoFields: bool=False,  #161 (line in Coconut source)
        ftCreateNoFreqs: bool=False,  #162 (line in Coconut source)
        ftCreateStopwords: Maybe[_coconut.typing.Sequence[ByteString]]=nothing,  #163 (line in Coconut source)
        ftCreateSkipInitialScan: bool=False):  #164 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftCreateOn, ftCreateIndexAll, ftCreatePrefixes, ftCreateFilter, ftCreateLanguage, ftCreateLanguageField, ftCreateScore, ftCreateScoreField, ftCreatePayloadField, ftCreateMaxTextFields, ftCreateTemporarySeconds, ftCreateNoOffsets, ftCreateNoHl, ftCreateNoFields, ftCreateNoFreqs, ftCreateStopwords, ftCreateSkipInitialScan))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16]}  #147 (line in Coconut source)
        _field_defaults = {"ftCreateOn": __new__.__defaults__[0], "ftCreateIndexAll": __new__.__defaults__[1], "ftCreatePrefixes": __new__.__defaults__[2], "ftCreateFilter": __new__.__defaults__[3], "ftCreateLanguage": __new__.__defaults__[4], "ftCreateLanguageField": __new__.__defaults__[5], "ftCreateScore": __new__.__defaults__[6], "ftCreateScoreField": __new__.__defaults__[7], "ftCreatePayloadField": __new__.__defaults__[8], "ftCreateMaxTextFields": __new__.__defaults__[9], "ftCreateTemporarySeconds": __new__.__defaults__[10], "ftCreateNoOffsets": __new__.__defaults__[11], "ftCreateNoHl": __new__.__defaults__[12], "ftCreateNoFields": __new__.__defaults__[13], "ftCreateNoFreqs": __new__.__defaults__[14], "ftCreateStopwords": __new__.__defaults__[15], "ftCreateSkipInitialScan": __new__.__defaults__[16]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftCreateOn', 'ftCreateIndexAll', 'ftCreatePrefixes', 'ftCreateFilter', 'ftCreateLanguage', 'ftCreateLanguageField', 'ftCreateScore', 'ftCreateScoreField', 'ftCreatePayloadField', 'ftCreateMaxTextFields', 'ftCreateTemporarySeconds', 'ftCreateNoOffsets', 'ftCreateNoHl', 'ftCreateNoFields', 'ftCreateNoFreqs', 'ftCreateStopwords', 'ftCreateSkipInitialScan'))  #147 (line in Coconut source)

defaultFTCreateOpts: FTCreateOpts = FTCreateOpts()  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)


class FTAlterOpts(_coconut.NamedTuple("FTAlterOpts", [("ftAlterSkipInitialScan", 'bool')])):  #175 (line in Coconut source)
    """
    data FTAlterOpts = FTAlterOpts {..}
    """  #178 (line in Coconut source)


    #: defaultFTAlterOpts :: FTAlterOpts
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('ftAlterSkipInitialScan',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        ftAlterSkipInitialScan: bool  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftAlterSkipInitialScan,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    def __new__(cls, ftAlterSkipInitialScan: bool=False):  #175 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftAlterSkipInitialScan,))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #175 (line in Coconut source)
        _field_defaults = {"ftAlterSkipInitialScan": __new__.__defaults__[0]}  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftAlterSkipInitialScan',))  #175 (line in Coconut source)

defaultFTAlterOpts: FTAlterOpts = FTAlterOpts()  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


class FTExplainOpts(_coconut.NamedTuple("FTExplainOpts", [("ftExplainDialect", 'Maybe[int]')])):  #185 (line in Coconut source)
    """
    data FTExplainOpts = FTExplainOpts {..}
    """  #188 (line in Coconut source)


    #: defaultFTExplainOpts :: FTExplainOpts
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('ftExplainDialect',)  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        ftExplainDialect: Maybe[int]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftExplainDialect,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    def __new__(cls, ftExplainDialect: Maybe[int]=nothing):  #185 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftExplainDialect,))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #185 (line in Coconut source)
        _field_defaults = {"ftExplainDialect": __new__.__defaults__[0]}  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftExplainDialect',))  #185 (line in Coconut source)

defaultFTExplainOpts: FTExplainOpts = FTExplainOpts()  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


class _coconut_union_FTSearchContentMode(_coconut.union_base):  #195 (line in Coconut source)
    """
    data FTSearchContentMode = FTSearchReturnDocuments | FTSearchReturnIdsOnly
    """  #198 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSearchReturnDocuments], _coconut.typing.Type[FTSearchReturnIdsOnly]], ...]]'  #195 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSearchContentMode]]'  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        _coconut_union_variants = ('FTSearchReturnDocuments', 'FTSearchReturnIdsOnly')  #195 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSearchContentMode = _coconut.class_named(_coconut_py_str('FTSearchContentMode'))(_coconut_union_FTSearchContentMode)  #195 (line in Coconut source)
class FTSearchReturnDocuments(_coconut_union_FTSearchContentMode, _coconut.collections.namedtuple("FTSearchReturnDocuments", ()), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

class FTSearchReturnIdsOnly(_coconut_union_FTSearchContentMode, _coconut.collections.namedtuple("FTSearchReturnIdsOnly", ()), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)



if TYPE_CHECKING:  #195 (line in Coconut source)
    FTSearchContentMode: _coconut.typing.TypeAlias = FTSearchReturnDocuments | FTSearchReturnIdsOnly  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    _coconut_union_FTSearchContentMode.__union_variants__ = (FTSearchReturnDocuments, FTSearchReturnIdsOnly)  #195 (line in Coconut source)
    _coconut_union_FTSearchContentMode.__union__ = _coconut_union_FTSearchContentMode  #195 (line in Coconut source)
    FTSearchContentMode = _coconut_union_FTSearchContentMode  #195 (line in Coconut source)

class _coconut_union_FTSearchScoreMode(_coconut.union_base):  #203 (line in Coconut source)
    """
    data FTSearchScoreMode = FTSearchNoScores | FTSearchWithScores |
        FTSearchWithExplainScore
    """  #207 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSearchNoScores], _coconut.typing.Type[FTSearchWithScores], _coconut.typing.Type[FTSearchWithExplainScore]], ...]]'  #203 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSearchScoreMode]]'  #203 (line in Coconut source)
    else:  #203 (line in Coconut source)
        _coconut_union_variants = ('FTSearchNoScores', 'FTSearchWithScores', 'FTSearchWithExplainScore')  #203 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSearchScoreMode = _coconut.class_named(_coconut_py_str('FTSearchScoreMode'))(_coconut_union_FTSearchScoreMode)  #203 (line in Coconut source)
class FTSearchNoScores(_coconut_union_FTSearchScoreMode, _coconut.collections.namedtuple("FTSearchNoScores", ()), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ()  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

class FTSearchWithScores(_coconut_union_FTSearchScoreMode, _coconut.collections.namedtuple("FTSearchWithScores", ()), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ()  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

class FTSearchWithExplainScore(_coconut_union_FTSearchScoreMode, _coconut.collections.namedtuple("FTSearchWithExplainScore", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)



if TYPE_CHECKING:  #203 (line in Coconut source)
    FTSearchScoreMode: _coconut.typing.TypeAlias = FTSearchNoScores | FTSearchWithScores | FTSearchWithExplainScore  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    _coconut_union_FTSearchScoreMode.__union_variants__ = (FTSearchNoScores, FTSearchWithScores, FTSearchWithExplainScore)  #203 (line in Coconut source)
    _coconut_union_FTSearchScoreMode.__union__ = _coconut_union_FTSearchScoreMode  #203 (line in Coconut source)
    FTSearchScoreMode = _coconut_union_FTSearchScoreMode  #203 (line in Coconut source)

class _coconut_union_FTSearchPayloadMode(_coconut.union_base):  #213 (line in Coconut source)
    """
    data FTSearchPayloadMode = FTSearchNoPayloads | FTSearchWithPayloads
    """  #216 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSearchNoPayloads], _coconut.typing.Type[FTSearchWithPayloads]], ...]]'  #213 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSearchPayloadMode]]'  #213 (line in Coconut source)
    else:  #213 (line in Coconut source)
        _coconut_union_variants = ('FTSearchNoPayloads', 'FTSearchWithPayloads')  #213 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSearchPayloadMode = _coconut.class_named(_coconut_py_str('FTSearchPayloadMode'))(_coconut_union_FTSearchPayloadMode)  #213 (line in Coconut source)
class FTSearchNoPayloads(_coconut_union_FTSearchPayloadMode, _coconut.collections.namedtuple("FTSearchNoPayloads", ()), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ()  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)

class FTSearchWithPayloads(_coconut_union_FTSearchPayloadMode, _coconut.collections.namedtuple("FTSearchWithPayloads", ()), _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ()  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)



if TYPE_CHECKING:  #213 (line in Coconut source)
    FTSearchPayloadMode: _coconut.typing.TypeAlias = FTSearchNoPayloads | FTSearchWithPayloads  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    _coconut_union_FTSearchPayloadMode.__union_variants__ = (FTSearchNoPayloads, FTSearchWithPayloads)  #213 (line in Coconut source)
    _coconut_union_FTSearchPayloadMode.__union__ = _coconut_union_FTSearchPayloadMode  #213 (line in Coconut source)
    FTSearchPayloadMode = _coconut_union_FTSearchPayloadMode  #213 (line in Coconut source)

class _coconut_union_FTSearchSortKeysMode(_coconut.union_base):  #221 (line in Coconut source)
    """
    data FTSearchSortKeysMode = FTSearchNoSortKeys | FTSearchWithSortKeys
    """  #224 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSearchNoSortKeys], _coconut.typing.Type[FTSearchWithSortKeys]], ...]]'  #221 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSearchSortKeysMode]]'  #221 (line in Coconut source)
    else:  #221 (line in Coconut source)
        _coconut_union_variants = ('FTSearchNoSortKeys', 'FTSearchWithSortKeys')  #221 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSearchSortKeysMode = _coconut.class_named(_coconut_py_str('FTSearchSortKeysMode'))(_coconut_union_FTSearchSortKeysMode)  #221 (line in Coconut source)
class FTSearchNoSortKeys(_coconut_union_FTSearchSortKeysMode, _coconut.collections.namedtuple("FTSearchNoSortKeys", ()), _coconut.union_variant):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ()  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)

class FTSearchWithSortKeys(_coconut_union_FTSearchSortKeysMode, _coconut.collections.namedtuple("FTSearchWithSortKeys", ()), _coconut.union_variant):  #226 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ()  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)



if TYPE_CHECKING:  #221 (line in Coconut source)
    FTSearchSortKeysMode: _coconut.typing.TypeAlias = FTSearchNoSortKeys | FTSearchWithSortKeys  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    _coconut_union_FTSearchSortKeysMode.__union_variants__ = (FTSearchNoSortKeys, FTSearchWithSortKeys)  #221 (line in Coconut source)
    _coconut_union_FTSearchSortKeysMode.__union__ = _coconut_union_FTSearchSortKeysMode  #221 (line in Coconut source)
    FTSearchSortKeysMode = _coconut_union_FTSearchSortKeysMode  #221 (line in Coconut source)

class _coconut_union_FTReturnField(_coconut.union_base):  #229 (line in Coconut source)
    """
    data FTReturnField = FTReturnField ByteString | FTReturnFieldAs ByteString
        ByteString
    -- (Haskell's FTReturnField constructor is FTReturnFieldNamed here)
    """  #234 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTReturnFieldNamed], _coconut.typing.Type[FTReturnFieldAs]], ...]]'  #229 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTReturnField]]'  #229 (line in Coconut source)
    else:  #229 (line in Coconut source)
        _coconut_union_variants = ('FTReturnFieldNamed', 'FTReturnFieldAs')  #229 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTReturnField = _coconut.class_named(_coconut_py_str('FTReturnField'))(_coconut_union_FTReturnField)  #229 (line in Coconut source)
class FTReturnFieldNamed(_coconut_union_FTReturnField, _coconut.NamedTuple("FTReturnFieldNamed", [("name", 'ByteString')]), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('name',)  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        name: ByteString  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #235 (line in Coconut source)
class FTReturnFieldAs(_coconut_union_FTReturnField, _coconut.NamedTuple("FTReturnFieldAs", [("name", 'ByteString'), ("alias", 'ByteString')]), _coconut.union_variant):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('name', 'alias')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        name: ByteString  #236 (line in Coconut source)
        alias: ByteString  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, alias,) = _coconut.data_field_getters(2)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'alias'))  #236 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    FTReturnField: _coconut.typing.TypeAlias = FTReturnFieldNamed | FTReturnFieldAs  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    _coconut_union_FTReturnField.__union_variants__ = (FTReturnFieldNamed, FTReturnFieldAs)  #229 (line in Coconut source)
    _coconut_union_FTReturnField.__union__ = _coconut_union_FTReturnField  #229 (line in Coconut source)
    FTReturnField = _coconut_union_FTReturnField  #229 (line in Coconut source)

class FTSummarizeOpts(_coconut.NamedTuple("FTSummarizeOpts", [("ftSummarizeFields", '_coconut.typing.Sequence[ByteString]'), ("ftSummarizeFrags", 'Maybe[int]'), ("ftSummarizeLen", 'Maybe[int]'), ("ftSummarizeSeparator", 'Maybe[ByteString]')])):  #239 (line in Coconut source)
    """
    data FTSummarizeOpts = FTSummarizeOpts {..}
    """  #247 (line in Coconut source)


    #: defaultFTSummarizeOpts :: FTSummarizeOpts
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('ftSummarizeFields', 'ftSummarizeFrags', 'ftSummarizeLen', 'ftSummarizeSeparator')  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        ftSummarizeFields: _coconut.typing.Sequence[ByteString]  #239 (line in Coconut source)
        ftSummarizeFrags: Maybe[int]  #239 (line in Coconut source)
        ftSummarizeLen: Maybe[int]  #239 (line in Coconut source)
        ftSummarizeSeparator: Maybe[ByteString]  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftSummarizeFields, ftSummarizeFrags, ftSummarizeLen, ftSummarizeSeparator,) = _coconut.data_field_getters(4)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    def __new__(cls,  #239 (line in Coconut source)
        ftSummarizeFields: _coconut.typing.Sequence[ByteString]=[],  #240 (line in Coconut source)
        ftSummarizeFrags: Maybe[int]=nothing,  #241 (line in Coconut source)
        ftSummarizeLen: Maybe[int]=nothing,  #242 (line in Coconut source)
        ftSummarizeSeparator: Maybe[ByteString]=nothing):  #243 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftSummarizeFields, ftSummarizeFrags, ftSummarizeLen, ftSummarizeSeparator))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #239 (line in Coconut source)
        _field_defaults = {"ftSummarizeFields": __new__.__defaults__[0], "ftSummarizeFrags": __new__.__defaults__[1], "ftSummarizeLen": __new__.__defaults__[2], "ftSummarizeSeparator": __new__.__defaults__[3]}  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftSummarizeFields', 'ftSummarizeFrags', 'ftSummarizeLen', 'ftSummarizeSeparator'))  #239 (line in Coconut source)

defaultFTSummarizeOpts: FTSummarizeOpts = FTSummarizeOpts()  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)


class FTHighlightOpts(_coconut.NamedTuple("FTHighlightOpts", [("ftHighlightFields", '_coconut.typing.Sequence[ByteString]'), ("ftHighlightTags", 'Maybe[(_coconut.typing.Tuple[ByteString, ByteString])]')])):  #254 (line in Coconut source)
    """
    data FTHighlightOpts = FTHighlightOpts {..}
    """  #260 (line in Coconut source)


    #: defaultFTHighlightOpts :: FTHighlightOpts
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('ftHighlightFields', 'ftHighlightTags')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        ftHighlightFields: _coconut.typing.Sequence[ByteString]  #254 (line in Coconut source)
        ftHighlightTags: Maybe[(_coconut.typing.Tuple[ByteString, ByteString])]  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHighlightFields, ftHighlightTags,) = _coconut.data_field_getters(2)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    def __new__(cls,  #254 (line in Coconut source)
        ftHighlightFields: _coconut.typing.Sequence[ByteString]=[],  #255 (line in Coconut source)
        ftHighlightTags: Maybe[(_coconut.typing.Tuple[ByteString, ByteString])]=nothing):  #256 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftHighlightFields, ftHighlightTags))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #254 (line in Coconut source)
        _field_defaults = {"ftHighlightFields": __new__.__defaults__[0], "ftHighlightTags": __new__.__defaults__[1]}  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHighlightFields', 'ftHighlightTags'))  #254 (line in Coconut source)

defaultFTHighlightOpts: FTHighlightOpts = FTHighlightOpts()  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


class FTNumericFilter(_coconut.NamedTuple("FTNumericFilter", [("ftNumericFilterField", 'ByteString'), ("ftNumericFilterMin", 'float'), ("ftNumericFilterMax", 'float')])):  #267 (line in Coconut source)
    """
    data FTNumericFilter = FTNumericFilter {..}
    """  #274 (line in Coconut source)


    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('ftNumericFilterField', 'ftNumericFilterMin', 'ftNumericFilterMax')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        ftNumericFilterField: ByteString  #267 (line in Coconut source)
        ftNumericFilterMin: float  #267 (line in Coconut source)
        ftNumericFilterMax: float  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftNumericFilterField, ftNumericFilterMin, ftNumericFilterMax,) = _coconut.data_field_getters(3)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftNumericFilterField', 'ftNumericFilterMin', 'ftNumericFilterMax'))  #267 (line in Coconut source)

class FTGeoFilter(_coconut.NamedTuple("FTGeoFilter", [("ftGeoFilterField", 'ByteString'), ("ftGeoFilterLongitude", 'float'), ("ftGeoFilterLatitude", 'float'), ("ftGeoFilterRadius", 'float'), ("ftGeoFilterUnit", 'GeoUnit')])):  #277 (line in Coconut source)
    """
    data FTGeoFilter = FTGeoFilter {..}
    """  #286 (line in Coconut source)


    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('ftGeoFilterField', 'ftGeoFilterLongitude', 'ftGeoFilterLatitude', 'ftGeoFilterRadius', 'ftGeoFilterUnit')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        ftGeoFilterField: ByteString  #277 (line in Coconut source)
        ftGeoFilterLongitude: float  #277 (line in Coconut source)
        ftGeoFilterLatitude: float  #277 (line in Coconut source)
        ftGeoFilterRadius: float  #277 (line in Coconut source)
        ftGeoFilterUnit: GeoUnit  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftGeoFilterField, ftGeoFilterLongitude, ftGeoFilterLatitude, ftGeoFilterRadius, ftGeoFilterUnit,) = _coconut.data_field_getters(5)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftGeoFilterField', 'ftGeoFilterLongitude', 'ftGeoFilterLatitude', 'ftGeoFilterRadius', 'ftGeoFilterUnit'))  #277 (line in Coconut source)

class FTSortBy(_coconut.NamedTuple("FTSortBy", [("ftSortByField", 'ByteString'), ("ftSortByOrder", 'Maybe[SortOrder]')])):  #289 (line in Coconut source)
    """
    data FTSortBy = FTSortBy {..}
    """  #292 (line in Coconut source)


    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('ftSortByField', 'ftSortByOrder')  #289 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        ftSortByField: ByteString  #289 (line in Coconut source)
        ftSortByOrder: Maybe[SortOrder]  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftSortByField, ftSortByOrder,) = _coconut.data_field_getters(2)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftSortByField', 'ftSortByOrder'))  #289 (line in Coconut source)

class FTSearchOpts(_coconut.NamedTuple("FTSearchOpts", [("ftSearchContentMode", 'FTSearchContentMode'), ("ftSearchVerbatim", 'bool'), ("ftSearchNoStopWords", 'bool'), ("ftSearchScoreMode", 'FTSearchScoreMode'), ("ftSearchPayloadMode", 'FTSearchPayloadMode'), ("ftSearchSortKeysMode", 'FTSearchSortKeysMode'), ("ftSearchNumericFilters", '_coconut.typing.Sequence[FTNumericFilter]'), ("ftSearchGeoFilters", '_coconut.typing.Sequence[FTGeoFilter]'), ("ftSearchInKeys", '_coconut.typing.Sequence[ByteString]'), ("ftSearchInFields", '_coconut.typing.Sequence[ByteString]'), ("ftSearchReturnFields", '_coconut.typing.Sequence[FTReturnField]'), ("ftSearchSummarize", 'Maybe[FTSummarizeOpts]'), ("ftSearchHighlight", 'Maybe[FTHighlightOpts]'), ("ftSearchSlop", 'Maybe[int]'), ("ftSearchTimeout", 'Maybe[int]'), ("ftSearchInOrder", 'bool'), ("ftSearchLanguage", 'Maybe[ByteString]'), ("ftSearchExpander", 'Maybe[ByteString]'), ("ftSearchScorer", 'Maybe[ByteString]'), ("ftSearchPayload", 'Maybe[ByteString]'), ("ftSearchSortBy", 'Maybe[FTSortBy]'), ("ftSearchLimit", 'Maybe[(_coconut.typing.Tuple[int, int])]'), ("ftSearchParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]'), ("ftSearchDialect", 'Maybe[int]')])):  #295 (line in Coconut source)
    """
    data FTSearchOpts = FTSearchOpts {..}
    """  #323 (line in Coconut source)


    #: defaultFTSearchOpts :: FTSearchOpts
    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ('ftSearchContentMode', 'ftSearchVerbatim', 'ftSearchNoStopWords', 'ftSearchScoreMode', 'ftSearchPayloadMode', 'ftSearchSortKeysMode', 'ftSearchNumericFilters', 'ftSearchGeoFilters', 'ftSearchInKeys', 'ftSearchInFields', 'ftSearchReturnFields', 'ftSearchSummarize', 'ftSearchHighlight', 'ftSearchSlop', 'ftSearchTimeout', 'ftSearchInOrder', 'ftSearchLanguage', 'ftSearchExpander', 'ftSearchScorer', 'ftSearchPayload', 'ftSearchSortBy', 'ftSearchLimit', 'ftSearchParams', 'ftSearchDialect')  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        ftSearchContentMode: FTSearchContentMode  #295 (line in Coconut source)
        ftSearchVerbatim: bool  #295 (line in Coconut source)
        ftSearchNoStopWords: bool  #295 (line in Coconut source)
        ftSearchScoreMode: FTSearchScoreMode  #295 (line in Coconut source)
        ftSearchPayloadMode: FTSearchPayloadMode  #295 (line in Coconut source)
        ftSearchSortKeysMode: FTSearchSortKeysMode  #295 (line in Coconut source)
        ftSearchNumericFilters: _coconut.typing.Sequence[FTNumericFilter]  #295 (line in Coconut source)
        ftSearchGeoFilters: _coconut.typing.Sequence[FTGeoFilter]  #295 (line in Coconut source)
        ftSearchInKeys: _coconut.typing.Sequence[ByteString]  #295 (line in Coconut source)
        ftSearchInFields: _coconut.typing.Sequence[ByteString]  #295 (line in Coconut source)
        ftSearchReturnFields: _coconut.typing.Sequence[FTReturnField]  #295 (line in Coconut source)
        ftSearchSummarize: Maybe[FTSummarizeOpts]  #295 (line in Coconut source)
        ftSearchHighlight: Maybe[FTHighlightOpts]  #295 (line in Coconut source)
        ftSearchSlop: Maybe[int]  #295 (line in Coconut source)
        ftSearchTimeout: Maybe[int]  #295 (line in Coconut source)
        ftSearchInOrder: bool  #295 (line in Coconut source)
        ftSearchLanguage: Maybe[ByteString]  #295 (line in Coconut source)
        ftSearchExpander: Maybe[ByteString]  #295 (line in Coconut source)
        ftSearchScorer: Maybe[ByteString]  #295 (line in Coconut source)
        ftSearchPayload: Maybe[ByteString]  #295 (line in Coconut source)
        ftSearchSortBy: Maybe[FTSortBy]  #295 (line in Coconut source)
        ftSearchLimit: Maybe[(_coconut.typing.Tuple[int, int])]  #295 (line in Coconut source)
        ftSearchParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #295 (line in Coconut source)
        ftSearchDialect: Maybe[int]  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftSearchContentMode, ftSearchVerbatim, ftSearchNoStopWords, ftSearchScoreMode, ftSearchPayloadMode, ftSearchSortKeysMode, ftSearchNumericFilters, ftSearchGeoFilters, ftSearchInKeys, ftSearchInFields, ftSearchReturnFields, ftSearchSummarize, ftSearchHighlight, ftSearchSlop, ftSearchTimeout, ftSearchInOrder, ftSearchLanguage, ftSearchExpander, ftSearchScorer, ftSearchPayload, ftSearchSortBy, ftSearchLimit, ftSearchParams, ftSearchDialect,) = _coconut.data_field_getters(24)  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)
    def __new__(cls,  #295 (line in Coconut source)
        ftSearchContentMode: FTSearchContentMode=FTSearchReturnDocuments(),  #296 (line in Coconut source)
        ftSearchVerbatim: bool=False,  #297 (line in Coconut source)
        ftSearchNoStopWords: bool=False,  #298 (line in Coconut source)
        ftSearchScoreMode: FTSearchScoreMode=FTSearchNoScores(),  #299 (line in Coconut source)
        ftSearchPayloadMode: FTSearchPayloadMode=FTSearchNoPayloads(),  #300 (line in Coconut source)
        ftSearchSortKeysMode: FTSearchSortKeysMode=FTSearchNoSortKeys(),  #301 (line in Coconut source)
        ftSearchNumericFilters: _coconut.typing.Sequence[FTNumericFilter]=[],  #302 (line in Coconut source)
        ftSearchGeoFilters: _coconut.typing.Sequence[FTGeoFilter]=[],  #303 (line in Coconut source)
        ftSearchInKeys: _coconut.typing.Sequence[ByteString]=[],  #304 (line in Coconut source)
        ftSearchInFields: _coconut.typing.Sequence[ByteString]=[],  #305 (line in Coconut source)
        ftSearchReturnFields: _coconut.typing.Sequence[FTReturnField]=[],  #306 (line in Coconut source)
        ftSearchSummarize: Maybe[FTSummarizeOpts]=nothing,  #307 (line in Coconut source)
        ftSearchHighlight: Maybe[FTHighlightOpts]=nothing,  #308 (line in Coconut source)
        ftSearchSlop: Maybe[int]=nothing,  #309 (line in Coconut source)
        ftSearchTimeout: Maybe[int]=nothing,  #310 (line in Coconut source)
        ftSearchInOrder: bool=False,  #311 (line in Coconut source)
        ftSearchLanguage: Maybe[ByteString]=nothing,  #312 (line in Coconut source)
        ftSearchExpander: Maybe[ByteString]=nothing,  #313 (line in Coconut source)
        ftSearchScorer: Maybe[ByteString]=nothing,  #314 (line in Coconut source)
        ftSearchPayload: Maybe[ByteString]=nothing,  #315 (line in Coconut source)
        ftSearchSortBy: Maybe[FTSortBy]=nothing,  #316 (line in Coconut source)
        ftSearchLimit: Maybe[(_coconut.typing.Tuple[int, int])]=nothing,  #317 (line in Coconut source)
        ftSearchParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[],  #318 (line in Coconut source)
        ftSearchDialect: Maybe[int]=nothing):  #319 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftSearchContentMode, ftSearchVerbatim, ftSearchNoStopWords, ftSearchScoreMode, ftSearchPayloadMode, ftSearchSortKeysMode, ftSearchNumericFilters, ftSearchGeoFilters, ftSearchInKeys, ftSearchInFields, ftSearchReturnFields, ftSearchSummarize, ftSearchHighlight, ftSearchSlop, ftSearchTimeout, ftSearchInOrder, ftSearchLanguage, ftSearchExpander, ftSearchScorer, ftSearchPayload, ftSearchSortBy, ftSearchLimit, ftSearchParams, ftSearchDialect))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23]}  #295 (line in Coconut source)
        _field_defaults = {"ftSearchContentMode": __new__.__defaults__[0], "ftSearchVerbatim": __new__.__defaults__[1], "ftSearchNoStopWords": __new__.__defaults__[2], "ftSearchScoreMode": __new__.__defaults__[3], "ftSearchPayloadMode": __new__.__defaults__[4], "ftSearchSortKeysMode": __new__.__defaults__[5], "ftSearchNumericFilters": __new__.__defaults__[6], "ftSearchGeoFilters": __new__.__defaults__[7], "ftSearchInKeys": __new__.__defaults__[8], "ftSearchInFields": __new__.__defaults__[9], "ftSearchReturnFields": __new__.__defaults__[10], "ftSearchSummarize": __new__.__defaults__[11], "ftSearchHighlight": __new__.__defaults__[12], "ftSearchSlop": __new__.__defaults__[13], "ftSearchTimeout": __new__.__defaults__[14], "ftSearchInOrder": __new__.__defaults__[15], "ftSearchLanguage": __new__.__defaults__[16], "ftSearchExpander": __new__.__defaults__[17], "ftSearchScorer": __new__.__defaults__[18], "ftSearchPayload": __new__.__defaults__[19], "ftSearchSortBy": __new__.__defaults__[20], "ftSearchLimit": __new__.__defaults__[21], "ftSearchParams": __new__.__defaults__[22], "ftSearchDialect": __new__.__defaults__[23]}  #295 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftSearchContentMode', 'ftSearchVerbatim', 'ftSearchNoStopWords', 'ftSearchScoreMode', 'ftSearchPayloadMode', 'ftSearchSortKeysMode', 'ftSearchNumericFilters', 'ftSearchGeoFilters', 'ftSearchInKeys', 'ftSearchInFields', 'ftSearchReturnFields', 'ftSearchSummarize', 'ftSearchHighlight', 'ftSearchSlop', 'ftSearchTimeout', 'ftSearchInOrder', 'ftSearchLanguage', 'ftSearchExpander', 'ftSearchScorer', 'ftSearchPayload', 'ftSearchSortBy', 'ftSearchLimit', 'ftSearchParams', 'ftSearchDialect'))  #295 (line in Coconut source)

defaultFTSearchOpts: FTSearchOpts = FTSearchOpts()  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


class _coconut_union_FTAggregateLoad(_coconut.union_base):  #330 (line in Coconut source)
    """
    data FTAggregateLoad = FTAggregateLoadAll | FTAggregateLoadFields (NonEmpty
        ByteString)
    """  #334 (line in Coconut source)
    __slots__ = ()  #330 (line in Coconut source)
    if TYPE_CHECKING:  #330 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTAggregateLoadAll], _coconut.typing.Type[FTAggregateLoadFields]], ...]]'  #330 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTAggregateLoad]]'  #330 (line in Coconut source)
    else:  #330 (line in Coconut source)
        _coconut_union_variants = ('FTAggregateLoadAll', 'FTAggregateLoadFields')  #330 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTAggregateLoad = _coconut.class_named(_coconut_py_str('FTAggregateLoad'))(_coconut_union_FTAggregateLoad)  #330 (line in Coconut source)
class FTAggregateLoadAll(_coconut_union_FTAggregateLoad, _coconut.collections.namedtuple("FTAggregateLoadAll", ()), _coconut.union_variant):  #335 (line in Coconut source)
    __slots__ = ()  #335 (line in Coconut source)
    _coconut_is_data = True  #335 (line in Coconut source)
    __match_args__ = ()  #335 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #335 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #335 (line in Coconut source)
    def __eq__(self, other):  #335 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #335 (line in Coconut source)
    def __hash__(self):  #335 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #335 (line in Coconut source)
    if not TYPE_CHECKING:  #335 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #335 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #335 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #335 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #335 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #335 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #335 (line in Coconut source)

class FTAggregateLoadFields(_coconut_union_FTAggregateLoad, _coconut.NamedTuple("FTAggregateLoadFields", [("x", '_coconut.typing.Sequence[ByteString]')]), _coconut.union_variant):  #336 (line in Coconut source)
    __slots__ = ()  #336 (line in Coconut source)
    _coconut_is_data = True  #336 (line in Coconut source)
    __match_args__ = ('x',)  #336 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #336 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #336 (line in Coconut source)
    def __eq__(self, other):  #336 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #336 (line in Coconut source)
    def __hash__(self):  #336 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #336 (line in Coconut source)
    if not TYPE_CHECKING:  #336 (line in Coconut source)
        x: _coconut.typing.Sequence[ByteString]  #336 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #336 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #336 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #336 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #336 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #336 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #336 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #336 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #336 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    FTAggregateLoad: _coconut.typing.TypeAlias = FTAggregateLoadAll | FTAggregateLoadFields  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    _coconut_union_FTAggregateLoad.__union_variants__ = (FTAggregateLoadAll, FTAggregateLoadFields)  #330 (line in Coconut source)
    _coconut_union_FTAggregateLoad.__union__ = _coconut_union_FTAggregateLoad  #330 (line in Coconut source)
    FTAggregateLoad = _coconut_union_FTAggregateLoad  #330 (line in Coconut source)

class FTSortProperty(_coconut.NamedTuple("FTSortProperty", [("ftSortPropertyName", 'ByteString'), ("ftSortPropertyOrder", 'Maybe[SortOrder]')])):  #339 (line in Coconut source)
    """
    data FTSortProperty = FTSortProperty {..}
    """  #345 (line in Coconut source)


    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ('ftSortPropertyName', 'ftSortPropertyOrder')  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        ftSortPropertyName: ByteString  #339 (line in Coconut source)
        ftSortPropertyOrder: Maybe[SortOrder]  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftSortPropertyName, ftSortPropertyOrder,) = _coconut.data_field_getters(2)  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftSortPropertyName', 'ftSortPropertyOrder'))  #339 (line in Coconut source)

class FTReduce(_coconut.NamedTuple("FTReduce", [("ftReduceFunction", 'ByteString'), ("ftReduceArgs", '_coconut.typing.Sequence[ByteString]'), ("ftReduceAlias", 'Maybe[ByteString]')])):  #348 (line in Coconut source)
    """
    data FTReduce = FTReduce {..}
    """  #355 (line in Coconut source)


    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('ftReduceFunction', 'ftReduceArgs', 'ftReduceAlias')  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        ftReduceFunction: ByteString  #348 (line in Coconut source)
        ftReduceArgs: _coconut.typing.Sequence[ByteString]  #348 (line in Coconut source)
        ftReduceAlias: Maybe[ByteString]  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftReduceFunction, ftReduceArgs, ftReduceAlias,) = _coconut.data_field_getters(3)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftReduceFunction', 'ftReduceArgs', 'ftReduceAlias'))  #348 (line in Coconut source)

class FTGroupBy(_coconut.NamedTuple("FTGroupBy", [("ftGroupByProperties", '_coconut.typing.Sequence[ByteString]'), ("ftGroupByReducers", '_coconut.typing.Sequence[FTReduce]')])):  #358 (line in Coconut source)
    """
    data FTGroupBy = FTGroupBy {..}
    """  #361 (line in Coconut source)


    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ('ftGroupByProperties', 'ftGroupByReducers')  #358 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        ftGroupByProperties: _coconut.typing.Sequence[ByteString]  #358 (line in Coconut source)
        ftGroupByReducers: _coconut.typing.Sequence[FTReduce]  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftGroupByProperties, ftGroupByReducers,) = _coconut.data_field_getters(2)  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftGroupByProperties', 'ftGroupByReducers'))  #358 (line in Coconut source)

class FTApply(_coconut.NamedTuple("FTApply", [("ftApplyExpression", 'ByteString'), ("ftApplyAlias", 'Maybe[ByteString]')])):  #364 (line in Coconut source)
    """
    data FTApply = FTApply {..}
    """  #367 (line in Coconut source)


    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('ftApplyExpression', 'ftApplyAlias')  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        ftApplyExpression: ByteString  #364 (line in Coconut source)
        ftApplyAlias: Maybe[ByteString]  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftApplyExpression, ftApplyAlias,) = _coconut.data_field_getters(2)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftApplyExpression', 'ftApplyAlias'))  #364 (line in Coconut source)

class FTCursorOpts(_coconut.NamedTuple("FTCursorOpts", [("ftCursorCount", 'Maybe[int]'), ("ftCursorMaxIdle", 'Maybe[int]')])):  #370 (line in Coconut source)
    """
    data FTCursorOpts = FTCursorOpts {..}
    """  #376 (line in Coconut source)


    #: defaultFTCursorOpts :: FTCursorOpts
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('ftCursorCount', 'ftCursorMaxIdle')  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        ftCursorCount: Maybe[int]  #370 (line in Coconut source)
        ftCursorMaxIdle: Maybe[int]  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftCursorCount, ftCursorMaxIdle,) = _coconut.data_field_getters(2)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    def __new__(cls,  #370 (line in Coconut source)
        ftCursorCount: Maybe[int]=nothing,  #371 (line in Coconut source)
        ftCursorMaxIdle: Maybe[int]=nothing):  #372 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftCursorCount, ftCursorMaxIdle))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #370 (line in Coconut source)
        _field_defaults = {"ftCursorCount": __new__.__defaults__[0], "ftCursorMaxIdle": __new__.__defaults__[1]}  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftCursorCount', 'ftCursorMaxIdle'))  #370 (line in Coconut source)

defaultFTCursorOpts: FTCursorOpts = FTCursorOpts()  #380 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #380 (line in Coconut source)


class FTAggregateOpts(_coconut.NamedTuple("FTAggregateOpts", [("ftAggregateVerbatim", 'bool'), ("ftAggregateLoad", 'Maybe[FTAggregateLoad]'), ("ftAggregateTimeout", 'Maybe[int]'), ("ftAggregateGroupBy", '_coconut.typing.Sequence[FTGroupBy]'), ("ftAggregateSortBy", 'Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[FTSortProperty], Maybe[int]])]'), ("ftAggregateApply", '_coconut.typing.Sequence[FTApply]'), ("ftAggregateLimit", 'Maybe[(_coconut.typing.Tuple[int, int])]'), ("ftAggregateFilter", 'Maybe[ByteString]'), ("ftAggregateCursor", 'Maybe[FTCursorOpts]'), ("ftAggregateParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]'), ("ftAggregateDialect", 'Maybe[int]')])):  #383 (line in Coconut source)
    """
    data FTAggregateOpts = FTAggregateOpts {..}
    """  #398 (line in Coconut source)


    #: defaultFTAggregateOpts :: FTAggregateOpts
    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('ftAggregateVerbatim', 'ftAggregateLoad', 'ftAggregateTimeout', 'ftAggregateGroupBy', 'ftAggregateSortBy', 'ftAggregateApply', 'ftAggregateLimit', 'ftAggregateFilter', 'ftAggregateCursor', 'ftAggregateParams', 'ftAggregateDialect')  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        ftAggregateVerbatim: bool  #383 (line in Coconut source)
        ftAggregateLoad: Maybe[FTAggregateLoad]  #383 (line in Coconut source)
        ftAggregateTimeout: Maybe[int]  #383 (line in Coconut source)
        ftAggregateGroupBy: _coconut.typing.Sequence[FTGroupBy]  #383 (line in Coconut source)
        ftAggregateSortBy: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[FTSortProperty], Maybe[int]])]  #383 (line in Coconut source)
        ftAggregateApply: _coconut.typing.Sequence[FTApply]  #383 (line in Coconut source)
        ftAggregateLimit: Maybe[(_coconut.typing.Tuple[int, int])]  #383 (line in Coconut source)
        ftAggregateFilter: Maybe[ByteString]  #383 (line in Coconut source)
        ftAggregateCursor: Maybe[FTCursorOpts]  #383 (line in Coconut source)
        ftAggregateParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #383 (line in Coconut source)
        ftAggregateDialect: Maybe[int]  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftAggregateVerbatim, ftAggregateLoad, ftAggregateTimeout, ftAggregateGroupBy, ftAggregateSortBy, ftAggregateApply, ftAggregateLimit, ftAggregateFilter, ftAggregateCursor, ftAggregateParams, ftAggregateDialect,) = _coconut.data_field_getters(11)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)
    def __new__(cls,  #383 (line in Coconut source)
        ftAggregateVerbatim: bool=False,  #384 (line in Coconut source)
        ftAggregateLoad: Maybe[FTAggregateLoad]=nothing,  #385 (line in Coconut source)
        ftAggregateTimeout: Maybe[int]=nothing,  #386 (line in Coconut source)
        ftAggregateGroupBy: _coconut.typing.Sequence[FTGroupBy]=[],  #387 (line in Coconut source)
        ftAggregateSortBy: Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[FTSortProperty], Maybe[int]])]=nothing,  #388 (line in Coconut source)
        ftAggregateApply: _coconut.typing.Sequence[FTApply]=[],  #389 (line in Coconut source)
        ftAggregateLimit: Maybe[(_coconut.typing.Tuple[int, int])]=nothing,  #390 (line in Coconut source)
        ftAggregateFilter: Maybe[ByteString]=nothing,  #391 (line in Coconut source)
        ftAggregateCursor: Maybe[FTCursorOpts]=nothing,  #392 (line in Coconut source)
        ftAggregateParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[],  #393 (line in Coconut source)
        ftAggregateDialect: Maybe[int]=nothing):  #394 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftAggregateVerbatim, ftAggregateLoad, ftAggregateTimeout, ftAggregateGroupBy, ftAggregateSortBy, ftAggregateApply, ftAggregateLimit, ftAggregateFilter, ftAggregateCursor, ftAggregateParams, ftAggregateDialect))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #383 (line in Coconut source)
        _field_defaults = {"ftAggregateVerbatim": __new__.__defaults__[0], "ftAggregateLoad": __new__.__defaults__[1], "ftAggregateTimeout": __new__.__defaults__[2], "ftAggregateGroupBy": __new__.__defaults__[3], "ftAggregateSortBy": __new__.__defaults__[4], "ftAggregateApply": __new__.__defaults__[5], "ftAggregateLimit": __new__.__defaults__[6], "ftAggregateFilter": __new__.__defaults__[7], "ftAggregateCursor": __new__.__defaults__[8], "ftAggregateParams": __new__.__defaults__[9], "ftAggregateDialect": __new__.__defaults__[10]}  #383 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftAggregateVerbatim', 'ftAggregateLoad', 'ftAggregateTimeout', 'ftAggregateGroupBy', 'ftAggregateSortBy', 'ftAggregateApply', 'ftAggregateLimit', 'ftAggregateFilter', 'ftAggregateCursor', 'ftAggregateParams', 'ftAggregateDialect'))  #383 (line in Coconut source)

defaultFTAggregateOpts: FTAggregateOpts = FTAggregateOpts()  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


class FTHybridSearchClause(_coconut.NamedTuple("FTHybridSearchClause", [("ftHybridSearchQuery", 'ByteString'), ("ftHybridSearchScorer", 'Maybe[ByteString]'), ("ftHybridSearchYieldScoreAs", 'Maybe[ByteString]')])):  #405 (line in Coconut source)
    """
    data FTHybridSearchClause = FTHybridSearchClause {..}
    """  #412 (line in Coconut source)


    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ('ftHybridSearchQuery', 'ftHybridSearchScorer', 'ftHybridSearchYieldScoreAs')  #405 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        ftHybridSearchQuery: ByteString  #405 (line in Coconut source)
        ftHybridSearchScorer: Maybe[ByteString]  #405 (line in Coconut source)
        ftHybridSearchYieldScoreAs: Maybe[ByteString]  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridSearchQuery, ftHybridSearchScorer, ftHybridSearchYieldScoreAs,) = _coconut.data_field_getters(3)  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridSearchQuery', 'ftHybridSearchScorer', 'ftHybridSearchYieldScoreAs'))  #405 (line in Coconut source)

class _coconut_union_FTHybridVectorQuery(_coconut.union_base):  #415 (line in Coconut source)
    """
    data FTHybridVectorQuery = FTHybridKnn Integer Integer (Maybe Integer) (Maybe
        ByteString) | FTHybridRange Integer Double (Maybe Double) (Maybe
        ByteString)
    """  #420 (line in Coconut source)

    __slots__ = ()  #415 (line in Coconut source)
    if TYPE_CHECKING:  #415 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTHybridKnn], _coconut.typing.Type[FTHybridRange]], ...]]'  #415 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTHybridVectorQuery]]'  #415 (line in Coconut source)
    else:  #415 (line in Coconut source)
        _coconut_union_variants = ('FTHybridKnn', 'FTHybridRange')  #415 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTHybridVectorQuery = _coconut.class_named(_coconut_py_str('FTHybridVectorQuery'))(_coconut_union_FTHybridVectorQuery)  #415 (line in Coconut source)
class FTHybridKnn(_coconut_union_FTHybridVectorQuery, _coconut.NamedTuple("FTHybridKnn", [("ftHybridKnnCount", 'int'), ("ftHybridKnnK", 'int'), ("ftHybridKnnEfRuntime", 'Maybe[int]'), ("ftHybridKnnYieldScoreAs", 'Maybe[ByteString]')]), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ('ftHybridKnnCount', 'ftHybridKnnK', 'ftHybridKnnEfRuntime', 'ftHybridKnnYieldScoreAs')  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        ftHybridKnnCount: int  #422 (line in Coconut source)
        ftHybridKnnK: int  #422 (line in Coconut source)
        ftHybridKnnEfRuntime: Maybe[int]  #422 (line in Coconut source)
        ftHybridKnnYieldScoreAs: Maybe[ByteString]  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridKnnCount, ftHybridKnnK, ftHybridKnnEfRuntime, ftHybridKnnYieldScoreAs,) = _coconut.data_field_getters(4)  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridKnnCount', 'ftHybridKnnK', 'ftHybridKnnEfRuntime', 'ftHybridKnnYieldScoreAs'))  #422 (line in Coconut source)

class FTHybridRange(_coconut_union_FTHybridVectorQuery, _coconut.NamedTuple("FTHybridRange", [("ftHybridRangeCount", 'int'), ("ftHybridRangeRadius", 'float'), ("ftHybridRangeEpsilon", 'Maybe[float]'), ("ftHybridRangeYieldScoreAs", 'Maybe[ByteString]')]), _coconut.union_variant):  #429 (line in Coconut source)
    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('ftHybridRangeCount', 'ftHybridRangeRadius', 'ftHybridRangeEpsilon', 'ftHybridRangeYieldScoreAs')  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        ftHybridRangeCount: int  #429 (line in Coconut source)
        ftHybridRangeRadius: float  #429 (line in Coconut source)
        ftHybridRangeEpsilon: Maybe[float]  #429 (line in Coconut source)
        ftHybridRangeYieldScoreAs: Maybe[ByteString]  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridRangeCount, ftHybridRangeRadius, ftHybridRangeEpsilon, ftHybridRangeYieldScoreAs,) = _coconut.data_field_getters(4)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridRangeCount', 'ftHybridRangeRadius', 'ftHybridRangeEpsilon', 'ftHybridRangeYieldScoreAs'))  #429 (line in Coconut source)


if TYPE_CHECKING:  #415 (line in Coconut source)
    FTHybridVectorQuery: _coconut.typing.TypeAlias = FTHybridKnn | FTHybridRange  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    _coconut_union_FTHybridVectorQuery.__union_variants__ = (FTHybridKnn, FTHybridRange)  #415 (line in Coconut source)
    _coconut_union_FTHybridVectorQuery.__union__ = _coconut_union_FTHybridVectorQuery  #415 (line in Coconut source)
    FTHybridVectorQuery = _coconut_union_FTHybridVectorQuery  #415 (line in Coconut source)

class FTHybridVSimClause(_coconut.NamedTuple("FTHybridVSimClause", [("ftHybridVSimField", 'ByteString'), ("ftHybridVSimVector", 'ByteString'), ("ftHybridVSimQuery", 'Maybe[FTHybridVectorQuery]'), ("ftHybridVSimFilter", 'Maybe[ByteString]')])):  #437 (line in Coconut source)
    """
    data FTHybridVSimClause = FTHybridVSimClause {..}
    """  #445 (line in Coconut source)


    __slots__ = ()  #437 (line in Coconut source)
    _coconut_is_data = True  #437 (line in Coconut source)
    __match_args__ = ('ftHybridVSimField', 'ftHybridVSimVector', 'ftHybridVSimQuery', 'ftHybridVSimFilter')  #437 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #437 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #437 (line in Coconut source)
    def __eq__(self, other):  #437 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #437 (line in Coconut source)
    def __hash__(self):  #437 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #437 (line in Coconut source)
    if not TYPE_CHECKING:  #437 (line in Coconut source)
        ftHybridVSimField: ByteString  #437 (line in Coconut source)
        ftHybridVSimVector: ByteString  #437 (line in Coconut source)
        ftHybridVSimQuery: Maybe[FTHybridVectorQuery]  #437 (line in Coconut source)
        ftHybridVSimFilter: Maybe[ByteString]  #437 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #437 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #437 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #437 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #437 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #437 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridVSimField, ftHybridVSimVector, ftHybridVSimQuery, ftHybridVSimFilter,) = _coconut.data_field_getters(4)  #437 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #437 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridVSimField', 'ftHybridVSimVector', 'ftHybridVSimQuery', 'ftHybridVSimFilter'))  #437 (line in Coconut source)

class _coconut_union_FTHybridCombine(_coconut.union_base):  #448 (line in Coconut source)
    """
    data FTHybridCombine = FTHybridCombineRRF Integer (Maybe Double) (Maybe
        Integer) (Maybe ByteString) | FTHybridCombineLinear Integer (Maybe (Double,
        Double)) (Maybe Integer) (Maybe ByteString)
    """  #453 (line in Coconut source)

    __slots__ = ()  #448 (line in Coconut source)
    if TYPE_CHECKING:  #448 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTHybridCombineRRF], _coconut.typing.Type[FTHybridCombineLinear]], ...]]'  #448 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTHybridCombine]]'  #448 (line in Coconut source)
    else:  #448 (line in Coconut source)
        _coconut_union_variants = ('FTHybridCombineRRF', 'FTHybridCombineLinear')  #448 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTHybridCombine = _coconut.class_named(_coconut_py_str('FTHybridCombine'))(_coconut_union_FTHybridCombine)  #448 (line in Coconut source)
class FTHybridCombineRRF(_coconut_union_FTHybridCombine, _coconut.NamedTuple("FTHybridCombineRRF", [("ftHybridRrfCount", 'int'), ("ftHybridRrfConstant", 'Maybe[float]'), ("ftHybridRrfWindow", 'Maybe[int]'), ("ftHybridRrfYieldScoreAs", 'Maybe[ByteString]')]), _coconut.union_variant):  #455 (line in Coconut source)
    __slots__ = ()  #455 (line in Coconut source)
    _coconut_is_data = True  #455 (line in Coconut source)
    __match_args__ = ('ftHybridRrfCount', 'ftHybridRrfConstant', 'ftHybridRrfWindow', 'ftHybridRrfYieldScoreAs')  #455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #455 (line in Coconut source)
    def __eq__(self, other):  #455 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #455 (line in Coconut source)
    def __hash__(self):  #455 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        ftHybridRrfCount: int  #455 (line in Coconut source)
        ftHybridRrfConstant: Maybe[float]  #455 (line in Coconut source)
        ftHybridRrfWindow: Maybe[int]  #455 (line in Coconut source)
        ftHybridRrfYieldScoreAs: Maybe[ByteString]  #455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridRrfCount, ftHybridRrfConstant, ftHybridRrfWindow, ftHybridRrfYieldScoreAs,) = _coconut.data_field_getters(4)  #455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #455 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridRrfCount', 'ftHybridRrfConstant', 'ftHybridRrfWindow', 'ftHybridRrfYieldScoreAs'))  #455 (line in Coconut source)

class FTHybridCombineLinear(_coconut_union_FTHybridCombine, _coconut.NamedTuple("FTHybridCombineLinear", [("ftHybridLinearCount", 'int'), ("ftHybridLinearAlphaBeta", 'Maybe[(_coconut.typing.Tuple[float, float])]'), ("ftHybridLinearWindow", 'Maybe[int]'), ("ftHybridLinearYieldScoreAs", 'Maybe[ByteString]')]), _coconut.union_variant):  #462 (line in Coconut source)
    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('ftHybridLinearCount', 'ftHybridLinearAlphaBeta', 'ftHybridLinearWindow', 'ftHybridLinearYieldScoreAs')  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        ftHybridLinearCount: int  #462 (line in Coconut source)
        ftHybridLinearAlphaBeta: Maybe[(_coconut.typing.Tuple[float, float])]  #462 (line in Coconut source)
        ftHybridLinearWindow: Maybe[int]  #462 (line in Coconut source)
        ftHybridLinearYieldScoreAs: Maybe[ByteString]  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridLinearCount, ftHybridLinearAlphaBeta, ftHybridLinearWindow, ftHybridLinearYieldScoreAs,) = _coconut.data_field_getters(4)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridLinearCount', 'ftHybridLinearAlphaBeta', 'ftHybridLinearWindow', 'ftHybridLinearYieldScoreAs'))  #462 (line in Coconut source)


if TYPE_CHECKING:  #448 (line in Coconut source)
    FTHybridCombine: _coconut.typing.TypeAlias = FTHybridCombineRRF | FTHybridCombineLinear  #448 (line in Coconut source)
else:  #448 (line in Coconut source)
    _coconut_union_FTHybridCombine.__union_variants__ = (FTHybridCombineRRF, FTHybridCombineLinear)  #448 (line in Coconut source)
    _coconut_union_FTHybridCombine.__union__ = _coconut_union_FTHybridCombine  #448 (line in Coconut source)
    FTHybridCombine = _coconut_union_FTHybridCombine  #448 (line in Coconut source)

class _coconut_union_FTHybridSort(_coconut.union_base):  #470 (line in Coconut source)
    """
    data FTHybridSort = FTHybridSortBy ByteString (Maybe SortOrder) |
        FTHybridNoSort
    """  #474 (line in Coconut source)
    __slots__ = ()  #470 (line in Coconut source)
    if TYPE_CHECKING:  #470 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTHybridSortBy], _coconut.typing.Type[FTHybridNoSort]], ...]]'  #470 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTHybridSort]]'  #470 (line in Coconut source)
    else:  #470 (line in Coconut source)
        _coconut_union_variants = ('FTHybridSortBy', 'FTHybridNoSort')  #470 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTHybridSort = _coconut.class_named(_coconut_py_str('FTHybridSort'))(_coconut_union_FTHybridSort)  #470 (line in Coconut source)
class FTHybridSortBy(_coconut_union_FTHybridSort, _coconut.NamedTuple("FTHybridSortBy", [("name", 'ByteString'), ("order", 'Maybe[SortOrder]')]), _coconut.union_variant):  #475 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('name', 'order')  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        name: ByteString  #475 (line in Coconut source)
        order: Maybe[SortOrder]  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, order,) = _coconut.data_field_getters(2)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'order'))  #475 (line in Coconut source)
class FTHybridNoSort(_coconut_union_FTHybridSort, _coconut.collections.namedtuple("FTHybridNoSort", ()), _coconut.union_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ()  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)



if TYPE_CHECKING:  #470 (line in Coconut source)
    FTHybridSort: _coconut.typing.TypeAlias = FTHybridSortBy | FTHybridNoSort  #470 (line in Coconut source)
else:  #470 (line in Coconut source)
    _coconut_union_FTHybridSort.__union_variants__ = (FTHybridSortBy, FTHybridNoSort)  #470 (line in Coconut source)
    _coconut_union_FTHybridSort.__union__ = _coconut_union_FTHybridSort  #470 (line in Coconut source)
    FTHybridSort = _coconut_union_FTHybridSort  #470 (line in Coconut source)

class _coconut_union_FTHybridLoad(_coconut.union_base):  #479 (line in Coconut source)
    """
    data FTHybridLoad = FTHybridLoadFields (NonEmpty ByteString) | FTHybridLoadAll
    """  #482 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    if TYPE_CHECKING:  #479 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTHybridLoadFields], _coconut.typing.Type[FTHybridLoadAll]], ...]]'  #479 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTHybridLoad]]'  #479 (line in Coconut source)
    else:  #479 (line in Coconut source)
        _coconut_union_variants = ('FTHybridLoadFields', 'FTHybridLoadAll')  #479 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTHybridLoad = _coconut.class_named(_coconut_py_str('FTHybridLoad'))(_coconut_union_FTHybridLoad)  #479 (line in Coconut source)
class FTHybridLoadFields(_coconut_union_FTHybridLoad, _coconut.NamedTuple("FTHybridLoadFields", [("x", '_coconut.typing.Sequence[ByteString]')]), _coconut.union_variant):  #483 (line in Coconut source)
    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('x',)  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        x: _coconut.typing.Sequence[ByteString]  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #483 (line in Coconut source)
class FTHybridLoadAll(_coconut_union_FTHybridLoad, _coconut.collections.namedtuple("FTHybridLoadAll", ()), _coconut.union_variant):  #484 (line in Coconut source)
    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ()  #484 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)



if TYPE_CHECKING:  #479 (line in Coconut source)
    FTHybridLoad: _coconut.typing.TypeAlias = FTHybridLoadFields | FTHybridLoadAll  #479 (line in Coconut source)
else:  #479 (line in Coconut source)
    _coconut_union_FTHybridLoad.__union_variants__ = (FTHybridLoadFields, FTHybridLoadAll)  #479 (line in Coconut source)
    _coconut_union_FTHybridLoad.__union__ = _coconut_union_FTHybridLoad  #479 (line in Coconut source)
    FTHybridLoad = _coconut_union_FTHybridLoad  #479 (line in Coconut source)

class FTHybridOpts(_coconut.NamedTuple("FTHybridOpts", [("ftHybridCombine", 'Maybe[FTHybridCombine]'), ("ftHybridLimit", 'Maybe[(_coconut.typing.Tuple[int, int])]'), ("ftHybridSorting", 'Maybe[FTHybridSort]'), ("ftHybridParams", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]'), ("ftHybridTimeout", 'Maybe[int]'), ("ftHybridFormat", 'Maybe[ByteString]'), ("ftHybridLoad", 'Maybe[FTHybridLoad]'), ("ftHybridGroupBy", '_coconut.typing.Sequence[FTGroupBy]'), ("ftHybridApply", '_coconut.typing.Sequence[FTApply]'), ("ftHybridFilter", 'Maybe[ByteString]'), ("ftHybridDialect", 'Maybe[int]')])):  #487 (line in Coconut source)
    """
    data FTHybridOpts = FTHybridOpts {..}
    """  #502 (line in Coconut source)


    #: defaultFTHybridOpts :: FTHybridOpts
    __slots__ = ()  #487 (line in Coconut source)
    _coconut_is_data = True  #487 (line in Coconut source)
    __match_args__ = ('ftHybridCombine', 'ftHybridLimit', 'ftHybridSorting', 'ftHybridParams', 'ftHybridTimeout', 'ftHybridFormat', 'ftHybridLoad', 'ftHybridGroupBy', 'ftHybridApply', 'ftHybridFilter', 'ftHybridDialect')  #487 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #487 (line in Coconut source)
    def __eq__(self, other):  #487 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #487 (line in Coconut source)
    def __hash__(self):  #487 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #487 (line in Coconut source)
    if not TYPE_CHECKING:  #487 (line in Coconut source)
        ftHybridCombine: Maybe[FTHybridCombine]  #487 (line in Coconut source)
        ftHybridLimit: Maybe[(_coconut.typing.Tuple[int, int])]  #487 (line in Coconut source)
        ftHybridSorting: Maybe[FTHybridSort]  #487 (line in Coconut source)
        ftHybridParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]  #487 (line in Coconut source)
        ftHybridTimeout: Maybe[int]  #487 (line in Coconut source)
        ftHybridFormat: Maybe[ByteString]  #487 (line in Coconut source)
        ftHybridLoad: Maybe[FTHybridLoad]  #487 (line in Coconut source)
        ftHybridGroupBy: _coconut.typing.Sequence[FTGroupBy]  #487 (line in Coconut source)
        ftHybridApply: _coconut.typing.Sequence[FTApply]  #487 (line in Coconut source)
        ftHybridFilter: Maybe[ByteString]  #487 (line in Coconut source)
        ftHybridDialect: Maybe[int]  #487 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #487 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #487 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #487 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #487 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #487 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftHybridCombine, ftHybridLimit, ftHybridSorting, ftHybridParams, ftHybridTimeout, ftHybridFormat, ftHybridLoad, ftHybridGroupBy, ftHybridApply, ftHybridFilter, ftHybridDialect,) = _coconut.data_field_getters(11)  #487 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #487 (line in Coconut source)
    def __new__(cls,  #487 (line in Coconut source)
        ftHybridCombine: Maybe[FTHybridCombine]=nothing,  #488 (line in Coconut source)
        ftHybridLimit: Maybe[(_coconut.typing.Tuple[int, int])]=nothing,  #489 (line in Coconut source)
        ftHybridSorting: Maybe[FTHybridSort]=nothing,  #490 (line in Coconut source)
        ftHybridParams: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString])]=[],  #491 (line in Coconut source)
        ftHybridTimeout: Maybe[int]=nothing,  #492 (line in Coconut source)
        ftHybridFormat: Maybe[ByteString]=nothing,  #493 (line in Coconut source)
        ftHybridLoad: Maybe[FTHybridLoad]=nothing,  #494 (line in Coconut source)
        ftHybridGroupBy: _coconut.typing.Sequence[FTGroupBy]=[],  #495 (line in Coconut source)
        ftHybridApply: _coconut.typing.Sequence[FTApply]=[],  #496 (line in Coconut source)
        ftHybridFilter: Maybe[ByteString]=nothing,  #497 (line in Coconut source)
        ftHybridDialect: Maybe[int]=nothing):  #498 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftHybridCombine, ftHybridLimit, ftHybridSorting, ftHybridParams, ftHybridTimeout, ftHybridFormat, ftHybridLoad, ftHybridGroupBy, ftHybridApply, ftHybridFilter, ftHybridDialect))  #487 (line in Coconut source)
    if not TYPE_CHECKING:  #487 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #487 (line in Coconut source)
        _field_defaults = {"ftHybridCombine": __new__.__defaults__[0], "ftHybridLimit": __new__.__defaults__[1], "ftHybridSorting": __new__.__defaults__[2], "ftHybridParams": __new__.__defaults__[3], "ftHybridTimeout": __new__.__defaults__[4], "ftHybridFormat": __new__.__defaults__[5], "ftHybridLoad": __new__.__defaults__[6], "ftHybridGroupBy": __new__.__defaults__[7], "ftHybridApply": __new__.__defaults__[8], "ftHybridFilter": __new__.__defaults__[9], "ftHybridDialect": __new__.__defaults__[10]}  #487 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftHybridCombine', 'ftHybridLimit', 'ftHybridSorting', 'ftHybridParams', 'ftHybridTimeout', 'ftHybridFormat', 'ftHybridLoad', 'ftHybridGroupBy', 'ftHybridApply', 'ftHybridFilter', 'ftHybridDialect'))  #487 (line in Coconut source)

defaultFTHybridOpts: FTHybridOpts = FTHybridOpts()  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)


class _coconut_union_FTProfileQueryType(_coconut.union_base):  #509 (line in Coconut source)
    """
    data FTProfileQueryType = FTProfileSearch | FTProfileHybrid |
        FTProfileAggregate
    """  #513 (line in Coconut source)
    __slots__ = ()  #509 (line in Coconut source)
    if TYPE_CHECKING:  #509 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTProfileSearch], _coconut.typing.Type[FTProfileHybrid], _coconut.typing.Type[FTProfileAggregate]], ...]]'  #509 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTProfileQueryType]]'  #509 (line in Coconut source)
    else:  #509 (line in Coconut source)
        _coconut_union_variants = ('FTProfileSearch', 'FTProfileHybrid', 'FTProfileAggregate')  #509 (line in Coconut source)

    if TYPE_CHECKING:  #519 (line in Coconut source)
        def __encode__(self: FTProfileQueryType) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #519 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #519 (line in Coconut source)
                if _coconut.isinstance(self, FTProfileSearch) or _coconut.isinstance(self, FTProfileHybrid) or _coconut.isinstance(self, FTProfileAggregate):  #519 (line in Coconut source)
                    pass  #519 (line in Coconut source)
                else:  #519 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #519 (line in Coconut source)
            if _coconut.isinstance(self, FTProfileSearch):  #521 (line in Coconut source)
                return b"SEARCH"  #521 (line in Coconut source)
            if _coconut.isinstance(self, FTProfileHybrid):  #522 (line in Coconut source)
                return b"HYBRID"  #522 (line in Coconut source)
            if _coconut.isinstance(self, FTProfileAggregate):  #523 (line in Coconut source)
                return b"AGGREGATE"  #523 (line in Coconut source)


            raise _coconut.NotImplementedError  #519 (line in Coconut source)
    else:  #519 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #519 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #519 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #519 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #519 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
            if not _coconut_match_check_2:  #521 (line in Coconut source)
                if _coconut_match_args_len == 1:  #521 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #521 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, FTProfileSearch):  #521 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FTProfileSearch and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, FTProfileSearch, 'FTProfileSearch', 0)  #521 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #521 (line in Coconut source)
                            if not _coconut_match_kwargs:  #521 (line in Coconut source)
                                _coconut_match_check_2 = True  #521 (line in Coconut source)
                if _coconut_match_check_2:  #521 (line in Coconut source)

                    return b"SEARCH"  #521 (line in Coconut source)

            if not _coconut_match_check_2:  #522 (line in Coconut source)
                if _coconut_match_args_len == 1:  #522 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #522 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, FTProfileHybrid):  #522 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is FTProfileHybrid and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, FTProfileHybrid, 'FTProfileHybrid', 0)  #522 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #522 (line in Coconut source)
                            if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                _coconut_match_check_2 = True  #522 (line in Coconut source)
                if _coconut_match_check_2:  #522 (line in Coconut source)

                    return b"HYBRID"  #522 (line in Coconut source)

            if not _coconut_match_check_2:  #523 (line in Coconut source)
                if _coconut_match_args_len == 1:  #523 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #523 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, FTProfileAggregate):  #523 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is FTProfileAggregate and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, FTProfileAggregate, 'FTProfileAggregate', 0)  #523 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #523 (line in Coconut source)
                            if not _coconut_match_kwargs:  #523 (line in Coconut source)
                                _coconut_match_check_2 = True  #523 (line in Coconut source)
                if _coconut_match_check_2:  #523 (line in Coconut source)

                    return b"AGGREGATE"  #523 (line in Coconut source)



            if _coconut_match_check_2 is False:  #519 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #519 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #509 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTProfileQueryType = _coconut.class_named(_coconut_py_str('FTProfileQueryType'))(_coconut_union_FTProfileQueryType)  #509 (line in Coconut source)
class FTProfileSearch(_coconut_union_FTProfileQueryType, _coconut.collections.namedtuple("FTProfileSearch", ()), _coconut.union_variant):  #514 (line in Coconut source)
    __slots__ = ()  #514 (line in Coconut source)
    _coconut_is_data = True  #514 (line in Coconut source)
    __match_args__ = ()  #514 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #514 (line in Coconut source)
    def __eq__(self, other):  #514 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #514 (line in Coconut source)
    def __hash__(self):  #514 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #514 (line in Coconut source)
    if not TYPE_CHECKING:  #514 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #514 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #514 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #514 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #514 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #514 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #514 (line in Coconut source)

class FTProfileHybrid(_coconut_union_FTProfileQueryType, _coconut.collections.namedtuple("FTProfileHybrid", ()), _coconut.union_variant):  #515 (line in Coconut source)
    __slots__ = ()  #515 (line in Coconut source)
    _coconut_is_data = True  #515 (line in Coconut source)
    __match_args__ = ()  #515 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #515 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #515 (line in Coconut source)
    def __eq__(self, other):  #515 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #515 (line in Coconut source)
    def __hash__(self):  #515 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #515 (line in Coconut source)
    if not TYPE_CHECKING:  #515 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #515 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #515 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #515 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #515 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #515 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #515 (line in Coconut source)

class FTProfileAggregate(_coconut_union_FTProfileQueryType, _coconut.collections.namedtuple("FTProfileAggregate", ()), _coconut.union_variant):  #516 (line in Coconut source)
    __slots__ = ()  #516 (line in Coconut source)
    _coconut_is_data = True  #516 (line in Coconut source)
    __match_args__ = ()  #516 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #516 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #516 (line in Coconut source)
    def __eq__(self, other):  #516 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #516 (line in Coconut source)
    def __hash__(self):  #516 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #516 (line in Coconut source)
    if not TYPE_CHECKING:  #516 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #516 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #516 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #516 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #516 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #516 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #516 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    FTProfileQueryType: _coconut.typing.TypeAlias = FTProfileSearch | FTProfileHybrid | FTProfileAggregate  #509 (line in Coconut source)
else:  #509 (line in Coconut source)
    _coconut_union_FTProfileQueryType.__union_variants__ = (FTProfileSearch, FTProfileHybrid, FTProfileAggregate)  #509 (line in Coconut source)
    _coconut_union_FTProfileQueryType.__union__ = _coconut_union_FTProfileQueryType  #509 (line in Coconut source)
    FTProfileQueryType = _coconut_union_FTProfileQueryType  #509 (line in Coconut source)

class FTProfileOpts(_coconut.NamedTuple("FTProfileOpts", [("ftProfileLimited", 'bool')])):  #526 (line in Coconut source)
    """
    data FTProfileOpts = FTProfileOpts {..}
    """  #529 (line in Coconut source)


    #: defaultFTProfileOpts :: FTProfileOpts
    __slots__ = ()  #526 (line in Coconut source)
    _coconut_is_data = True  #526 (line in Coconut source)
    __match_args__ = ('ftProfileLimited',)  #526 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #526 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #526 (line in Coconut source)
    def __eq__(self, other):  #526 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #526 (line in Coconut source)
    def __hash__(self):  #526 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #526 (line in Coconut source)
    if not TYPE_CHECKING:  #526 (line in Coconut source)
        ftProfileLimited: bool  #526 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #526 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #526 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #526 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #526 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #526 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftProfileLimited,) = _coconut.data_field_getters(1)  #526 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #526 (line in Coconut source)
    def __new__(cls, ftProfileLimited: bool=False):  #526 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftProfileLimited,))  #526 (line in Coconut source)
    if not TYPE_CHECKING:  #526 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #526 (line in Coconut source)
        _field_defaults = {"ftProfileLimited": __new__.__defaults__[0]}  #526 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftProfileLimited',))  #526 (line in Coconut source)

defaultFTProfileOpts: FTProfileOpts = FTProfileOpts()  #533 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #533 (line in Coconut source)


class _coconut_union_FTSpellcheckTermsMode(_coconut.union_base):  #536 (line in Coconut source)
    """
    data FTSpellcheckTermsMode = FTSpellcheckInclude ByteString [ByteString] |
        FTSpellcheckExclude ByteString [ByteString]
    """  #540 (line in Coconut source)
    __slots__ = ()  #536 (line in Coconut source)
    if TYPE_CHECKING:  #536 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSpellcheckInclude], _coconut.typing.Type[FTSpellcheckExclude]], ...]]'  #536 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSpellcheckTermsMode]]'  #536 (line in Coconut source)
    else:  #536 (line in Coconut source)
        _coconut_union_variants = ('FTSpellcheckInclude', 'FTSpellcheckExclude')  #536 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSpellcheckTermsMode = _coconut.class_named(_coconut_py_str('FTSpellcheckTermsMode'))(_coconut_union_FTSpellcheckTermsMode)  #536 (line in Coconut source)
class FTSpellcheckInclude(_coconut_union_FTSpellcheckTermsMode, _coconut.NamedTuple("FTSpellcheckInclude", [("dictionary", 'ByteString'), ("terms", '_coconut.typing.Sequence[ByteString]')]), _coconut.union_variant):  #541 (line in Coconut source)
    __slots__ = ()  #541 (line in Coconut source)
    _coconut_is_data = True  #541 (line in Coconut source)
    __match_args__ = ('dictionary', 'terms')  #541 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #541 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #541 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #541 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #541 (line in Coconut source)
    def __eq__(self, other):  #541 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #541 (line in Coconut source)
    def __hash__(self):  #541 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #541 (line in Coconut source)
    if not TYPE_CHECKING:  #541 (line in Coconut source)
        dictionary: ByteString  #541 (line in Coconut source)
        terms: _coconut.typing.Sequence[ByteString]  #541 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #541 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #541 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #541 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #541 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #541 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dictionary, terms,) = _coconut.data_field_getters(2)  #541 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #541 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dictionary', 'terms'))  #541 (line in Coconut source)
class FTSpellcheckExclude(_coconut_union_FTSpellcheckTermsMode, _coconut.NamedTuple("FTSpellcheckExclude", [("dictionary", 'ByteString'), ("terms", '_coconut.typing.Sequence[ByteString]')]), _coconut.union_variant):  #542 (line in Coconut source)
    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('dictionary', 'terms')  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        dictionary: ByteString  #542 (line in Coconut source)
        terms: _coconut.typing.Sequence[ByteString]  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dictionary, terms,) = _coconut.data_field_getters(2)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dictionary', 'terms'))  #542 (line in Coconut source)


if TYPE_CHECKING:  #536 (line in Coconut source)
    FTSpellcheckTermsMode: _coconut.typing.TypeAlias = FTSpellcheckInclude | FTSpellcheckExclude  #536 (line in Coconut source)
else:  #536 (line in Coconut source)
    _coconut_union_FTSpellcheckTermsMode.__union_variants__ = (FTSpellcheckInclude, FTSpellcheckExclude)  #536 (line in Coconut source)
    _coconut_union_FTSpellcheckTermsMode.__union__ = _coconut_union_FTSpellcheckTermsMode  #536 (line in Coconut source)
    FTSpellcheckTermsMode = _coconut_union_FTSpellcheckTermsMode  #536 (line in Coconut source)

class FTSpellcheckOpts(_coconut.NamedTuple("FTSpellcheckOpts", [("ftSpellcheckDistance", 'Maybe[int]'), ("ftSpellcheckTermsMode", 'Maybe[FTSpellcheckTermsMode]'), ("ftSpellcheckDialect", 'Maybe[int]')])):  #545 (line in Coconut source)
    """
    data FTSpellcheckOpts = FTSpellcheckOpts {..}
    """  #552 (line in Coconut source)


    #: defaultFTSpellcheckOpts :: FTSpellcheckOpts
    __slots__ = ()  #545 (line in Coconut source)
    _coconut_is_data = True  #545 (line in Coconut source)
    __match_args__ = ('ftSpellcheckDistance', 'ftSpellcheckTermsMode', 'ftSpellcheckDialect')  #545 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #545 (line in Coconut source)
    def __eq__(self, other):  #545 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #545 (line in Coconut source)
    def __hash__(self):  #545 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #545 (line in Coconut source)
    if not TYPE_CHECKING:  #545 (line in Coconut source)
        ftSpellcheckDistance: Maybe[int]  #545 (line in Coconut source)
        ftSpellcheckTermsMode: Maybe[FTSpellcheckTermsMode]  #545 (line in Coconut source)
        ftSpellcheckDialect: Maybe[int]  #545 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #545 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #545 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #545 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #545 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #545 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftSpellcheckDistance, ftSpellcheckTermsMode, ftSpellcheckDialect,) = _coconut.data_field_getters(3)  #545 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #545 (line in Coconut source)
    def __new__(cls,  #545 (line in Coconut source)
        ftSpellcheckDistance: Maybe[int]=nothing,  #546 (line in Coconut source)
        ftSpellcheckTermsMode: Maybe[FTSpellcheckTermsMode]=nothing,  #547 (line in Coconut source)
        ftSpellcheckDialect: Maybe[int]=nothing):  #548 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftSpellcheckDistance, ftSpellcheckTermsMode, ftSpellcheckDialect))  #545 (line in Coconut source)
    if not TYPE_CHECKING:  #545 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #545 (line in Coconut source)
        _field_defaults = {"ftSpellcheckDistance": __new__.__defaults__[0], "ftSpellcheckTermsMode": __new__.__defaults__[1], "ftSpellcheckDialect": __new__.__defaults__[2]}  #545 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftSpellcheckDistance', 'ftSpellcheckTermsMode', 'ftSpellcheckDialect'))  #545 (line in Coconut source)

defaultFTSpellcheckOpts: FTSpellcheckOpts = FTSpellcheckOpts()  #556 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #556 (line in Coconut source)


class _coconut_union_FTSugAddOpts(_coconut.union_base):  #559 (line in Coconut source)
    """
    data FTSugAddOpts = FTSugAddDefault | FTSugAddWithPayload ByteString |
        FTSugAddIncrement | FTSugAddIncrementWithPayload ByteString
    """  #563 (line in Coconut source)
    __slots__ = ()  #559 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FTSugAddDefault], _coconut.typing.Type[FTSugAddWithPayload], _coconut.typing.Type[FTSugAddIncrement], _coconut.typing.Type[FTSugAddIncrementWithPayload]], ...]]'  #559 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FTSugAddOpts]]'  #559 (line in Coconut source)
    else:  #559 (line in Coconut source)
        _coconut_union_variants = ('FTSugAddDefault', 'FTSugAddWithPayload', 'FTSugAddIncrement', 'FTSugAddIncrementWithPayload')  #559 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FTSugAddOpts = _coconut.class_named(_coconut_py_str('FTSugAddOpts'))(_coconut_union_FTSugAddOpts)  #559 (line in Coconut source)
class FTSugAddDefault(_coconut_union_FTSugAddOpts, _coconut.collections.namedtuple("FTSugAddDefault", ()), _coconut.union_variant):  #564 (line in Coconut source)
    __slots__ = ()  #564 (line in Coconut source)
    _coconut_is_data = True  #564 (line in Coconut source)
    __match_args__ = ()  #564 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #564 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #564 (line in Coconut source)
    def __eq__(self, other):  #564 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #564 (line in Coconut source)
    def __hash__(self):  #564 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #564 (line in Coconut source)
    if not TYPE_CHECKING:  #564 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #564 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #564 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #564 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #564 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #564 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #564 (line in Coconut source)

class FTSugAddWithPayload(_coconut_union_FTSugAddOpts, _coconut.NamedTuple("FTSugAddWithPayload", [("x", 'ByteString')]), _coconut.union_variant):  #565 (line in Coconut source)
    __slots__ = ()  #565 (line in Coconut source)
    _coconut_is_data = True  #565 (line in Coconut source)
    __match_args__ = ('x',)  #565 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #565 (line in Coconut source)
    def __eq__(self, other):  #565 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #565 (line in Coconut source)
    def __hash__(self):  #565 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #565 (line in Coconut source)
    if not TYPE_CHECKING:  #565 (line in Coconut source)
        x: ByteString  #565 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #565 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #565 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #565 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #565 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #565 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #565 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #565 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #565 (line in Coconut source)
class FTSugAddIncrement(_coconut_union_FTSugAddOpts, _coconut.collections.namedtuple("FTSugAddIncrement", ()), _coconut.union_variant):  #566 (line in Coconut source)
    __slots__ = ()  #566 (line in Coconut source)
    _coconut_is_data = True  #566 (line in Coconut source)
    __match_args__ = ()  #566 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #566 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #566 (line in Coconut source)
    def __eq__(self, other):  #566 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #566 (line in Coconut source)
    def __hash__(self):  #566 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #566 (line in Coconut source)
    if not TYPE_CHECKING:  #566 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #566 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #566 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #566 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #566 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #566 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #566 (line in Coconut source)

class FTSugAddIncrementWithPayload(_coconut_union_FTSugAddOpts, _coconut.NamedTuple("FTSugAddIncrementWithPayload", [("x", 'ByteString')]), _coconut.union_variant):  #567 (line in Coconut source)
    __slots__ = ()  #567 (line in Coconut source)
    _coconut_is_data = True  #567 (line in Coconut source)
    __match_args__ = ('x',)  #567 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #567 (line in Coconut source)
    def __eq__(self, other):  #567 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #567 (line in Coconut source)
    def __hash__(self):  #567 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #567 (line in Coconut source)
    if not TYPE_CHECKING:  #567 (line in Coconut source)
        x: ByteString  #567 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #567 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #567 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #567 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #567 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #567 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #567 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #567 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #567 (line in Coconut source)


if TYPE_CHECKING:  #559 (line in Coconut source)
    FTSugAddOpts: _coconut.typing.TypeAlias = FTSugAddDefault | FTSugAddWithPayload | FTSugAddIncrement | FTSugAddIncrementWithPayload  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    _coconut_union_FTSugAddOpts.__union_variants__ = (FTSugAddDefault, FTSugAddWithPayload, FTSugAddIncrement, FTSugAddIncrementWithPayload)  #559 (line in Coconut source)
    _coconut_union_FTSugAddOpts.__union__ = _coconut_union_FTSugAddOpts  #559 (line in Coconut source)
    FTSugAddOpts = _coconut_union_FTSugAddOpts  #559 (line in Coconut source)

class FTCursorReadOpts(_coconut.NamedTuple("FTCursorReadOpts", [("ftCursorReadCount", 'Maybe[int]')])):  #570 (line in Coconut source)
    """
    data FTCursorReadOpts = FTCursorReadOpts {..}
    """  #573 (line in Coconut source)


    #: defaultFTCursorReadOpts :: FTCursorReadOpts
    __slots__ = ()  #570 (line in Coconut source)
    _coconut_is_data = True  #570 (line in Coconut source)
    __match_args__ = ('ftCursorReadCount',)  #570 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #570 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #570 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #570 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #570 (line in Coconut source)
    def __eq__(self, other):  #570 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #570 (line in Coconut source)
    def __hash__(self):  #570 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #570 (line in Coconut source)
    if not TYPE_CHECKING:  #570 (line in Coconut source)
        ftCursorReadCount: Maybe[int]  #570 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #570 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #570 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #570 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #570 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #570 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ftCursorReadCount,) = _coconut.data_field_getters(1)  #570 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #570 (line in Coconut source)
    def __new__(cls, ftCursorReadCount: Maybe[int]=nothing):  #570 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ftCursorReadCount,))  #570 (line in Coconut source)
    if not TYPE_CHECKING:  #570 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #570 (line in Coconut source)
        _field_defaults = {"ftCursorReadCount": __new__.__defaults__[0]}  #570 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ftCursorReadCount',))  #570 (line in Coconut source)

defaultFTCursorReadOpts: FTCursorReadOpts = FTCursorReadOpts()  #577 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #577 (line in Coconut source)


if TYPE_CHECKING:  #580 (line in Coconut source)
    def _fieldIdentifierToArgs(x: FTFieldIdentifier) -> T.List[T.Any]:  #580 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #580 (line in Coconut source)
            if _coconut.isinstance(x, FTFieldName) or _coconut.isinstance(x, FTFieldNameAs):  #580 (line in Coconut source)
                pass  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                _coconut.match_must_be_total(x)  #580 (line in Coconut source)
        if _coconut.isinstance(x, FTFieldName):  #582 (line in Coconut source)
            _coconut_case_name_0 = x.name  #582 (line in Coconut source)
            return [_coconut_case_name_0,]  #582 (line in Coconut source)
        if _coconut.isinstance(x, FTFieldNameAs):  #583 (line in Coconut source)
            _coconut_case_name_1 = x.name  #583 (line in Coconut source)
            alias = x.alias  #583 (line in Coconut source)
            return [_coconut_case_name_1, "AS", alias]  #583 (line in Coconut source)


        raise _coconut.NotImplementedError  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTFieldIdentifier', "return": 'T.List[T.Any]'})  #580 (line in Coconut source)
    def _fieldIdentifierToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        if not _coconut_match_check_3:  #582 (line in Coconut source)
            if _coconut_match_args_len == 1:  #582 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #582 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, FTFieldName):  #582 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is FTFieldName and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, FTFieldName, 'FTFieldName', 1)  #582 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #582 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #582 (line in Coconut source)
                        if not _coconut_match_kwargs:  #582 (line in Coconut source)
                            _coconut_match_check_3 = True  #582 (line in Coconut source)
            if _coconut_match_check_3:  #582 (line in Coconut source)
                name = _coconut_match_set_name_name  #582 (line in Coconut source)

                return [name,]  #582 (line in Coconut source)

        if not _coconut_match_check_3:  #583 (line in Coconut source)
            if _coconut_match_args_len == 1:  #583 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, FTFieldNameAs):  #583 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is FTFieldNameAs and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, FTFieldNameAs, 'FTFieldNameAs', 2)  #583 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #583 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_17[0]  #583 (line in Coconut source)
                        _coconut_match_set_name_alias = _coconut_match_temp_17[1]  #583 (line in Coconut source)
                        if not _coconut_match_kwargs:  #583 (line in Coconut source)
                            _coconut_match_check_3 = True  #583 (line in Coconut source)
            if _coconut_match_check_3:  #583 (line in Coconut source)
                name = _coconut_match_set_name_name  #583 (line in Coconut source)
                alias = _coconut_match_set_name_alias  #583 (line in Coconut source)

                return [name, "AS", alias]  #583 (line in Coconut source)



        if _coconut_match_check_3 is False:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fieldIdentifierToArgs', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)




if TYPE_CHECKING:  #586 (line in Coconut source)
    def _sortableToArgs(x: FTSortable) -> T.List[T.Any]:  #586 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #586 (line in Coconut source)
            if _coconut.isinstance(x, FTSortableNormalized) or _coconut.isinstance(x, FTSortableUnf):  #586 (line in Coconut source)
                pass  #586 (line in Coconut source)
            else:  #586 (line in Coconut source)
                _coconut.match_must_be_total(x)  #586 (line in Coconut source)
        if _coconut.isinstance(x, FTSortableNormalized):  #588 (line in Coconut source)
            return ["SORTABLE",]  #588 (line in Coconut source)
        if _coconut.isinstance(x, FTSortableUnf):  #589 (line in Coconut source)
            return ["SORTABLE", "UNF"]  #589 (line in Coconut source)


        raise _coconut.NotImplementedError  #586 (line in Coconut source)
else:  #586 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTSortable', "return": 'T.List[T.Any]'})  #586 (line in Coconut source)
    def _sortableToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        if not _coconut_match_check_4:  #588 (line in Coconut source)
            if _coconut_match_args_len == 1:  #588 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, FTSortableNormalized):  #588 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is FTSortableNormalized and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, FTSortableNormalized, 'FTSortableNormalized', 0)  #588 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_4 = True  #588 (line in Coconut source)
            if _coconut_match_check_4:  #588 (line in Coconut source)

                return ["SORTABLE",]  #588 (line in Coconut source)

        if not _coconut_match_check_4:  #589 (line in Coconut source)
            if _coconut_match_args_len == 1:  #589 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #589 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, FTSortableUnf):  #589 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is FTSortableUnf and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, FTSortableUnf, 'FTSortableUnf', 0)  #589 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #589 (line in Coconut source)
                        if not _coconut_match_kwargs:  #589 (line in Coconut source)
                            _coconut_match_check_4 = True  #589 (line in Coconut source)
            if _coconut_match_check_4:  #589 (line in Coconut source)

                return ["SORTABLE", "UNF"]  #589 (line in Coconut source)



        if _coconut_match_check_4 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sortableToArgs', _coconut_match_args, _coconut_match_kwargs)  #586 (line in Coconut source)




def _commonFieldOptsToArgs(opts: FTCommonFieldOpts) -> T.List[T.Any]:  #592 (line in Coconut source)
    return [  #593 (line in Coconut source)
        *flag(opts.ftCommonFieldWithSuffixTrie, "WITHSUFFIXTRIE"),  #594 (line in Coconut source)
        *flag(opts.ftCommonFieldIndexEmpty, "INDEXEMPTY"),  #595 (line in Coconut source)
        *flag(opts.ftCommonFieldIndexMissing, "INDEXMISSING"),  #596 (line in Coconut source)
        *maybe([], _sortableToArgs, opts.ftCommonFieldSortable),  #597 (line in Coconut source)
        *flag(opts.ftCommonFieldNoIndex, "NOINDEX")]  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commonFieldOptsToArgs)  #592 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    def _createFieldToArgs(field: FTCreateField) -> T.List[T.Any]:  #602 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #602 (line in Coconut source)
            if _coconut.isinstance(field, FTCreateTextField) or _coconut.isinstance(field, FTCreateTagField) or _coconut.isinstance(field, FTCreateNumericField) or _coconut.isinstance(field, FTCreateGeoField) or _coconut.isinstance(field, FTCreateGeoShapeField) or _coconut.isinstance(field, FTCreateVectorField):  #602 (line in Coconut source)
                pass  #602 (line in Coconut source)
            else:  #602 (line in Coconut source)
                _coconut.match_must_be_total(field)  #602 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateTextField):  #604 (line in Coconut source)
            _coconut_case_identifier_0 = field.identifier  #605 (line in Coconut source)
            _coconut_case_opts_0 = field.opts  #605 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_0),  #605 (line in Coconut source)
                "TEXT",  #606 (line in Coconut source)
                *option(_coconut_case_opts_0.ftTextFieldWeight, "WEIGHT"),  #607 (line in Coconut source)
                *flag(_coconut_case_opts_0.ftTextFieldNoStem, "NOSTEM"),  #608 (line in Coconut source)
                *option(_coconut_case_opts_0.ftTextFieldPhonetic, "PHONETIC"),  #609 (line in Coconut source)
                *_commonFieldOptsToArgs(_coconut_case_opts_0.ftTextFieldCommonOpts)]  #610 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateTagField):  #612 (line in Coconut source)
            _coconut_case_identifier_1 = field.identifier  #613 (line in Coconut source)
            _coconut_case_opts_1 = field.opts  #613 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_1),  #613 (line in Coconut source)
                "TAG",  #614 (line in Coconut source)
                *option(_coconut_case_opts_1.ftTagFieldSeparator, "SEPARATOR"),  #615 (line in Coconut source)
                *flag(_coconut_case_opts_1.ftTagFieldCaseSensitive, "CASESENSITIVE"),  #616 (line in Coconut source)
                *_commonFieldOptsToArgs(_coconut_case_opts_1.ftTagFieldCommonOpts)]  #617 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateNumericField):  #619 (line in Coconut source)
            _coconut_case_identifier_2 = field.identifier  #619 (line in Coconut source)
            _coconut_case_opts_2 = field.opts  #619 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_2), "NUMERIC", *_commonFieldOptsToArgs(_coconut_case_opts_2)]  #620 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateGeoField):  #621 (line in Coconut source)
            _coconut_case_identifier_3 = field.identifier  #621 (line in Coconut source)
            _coconut_case_opts_3 = field.opts  #621 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_3), "GEO", *_commonFieldOptsToArgs(_coconut_case_opts_3)]  #622 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateGeoShapeField):  #623 (line in Coconut source)
            _coconut_case_identifier_4 = field.identifier  #624 (line in Coconut source)
            _coconut_case_opts_4 = field.opts  #624 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_4),  #624 (line in Coconut source)
                "GEOSHAPE",  #625 (line in Coconut source)
                *option(_coconut_case_opts_4.ftGeoShapeFieldCoordSystem, "COORD_SYSTEM"),  #626 (line in Coconut source)
                *_commonFieldOptsToArgs(_coconut_case_opts_4.ftGeoShapeFieldCommonOpts)]  #627 (line in Coconut source)
        if _coconut.isinstance(field, FTCreateVectorField):  #629 (line in Coconut source)
            _coconut_case_identifier_5 = field.identifier  #630 (line in Coconut source)
            _coconut_case_opts_5 = field.opts  #630 (line in Coconut source)
            return [*_fieldIdentifierToArgs(_coconut_case_identifier_5),  #630 (line in Coconut source)
                "VECTOR",  #631 (line in Coconut source)
                _coconut_case_opts_5.ftVectorFieldAlgorithm,  #632 (line in Coconut source)
                len(_coconut_case_opts_5.ftVectorFieldAttributes) * 2,  #633 (line in Coconut source)
                *flatten(_coconut_case_opts_5.ftVectorFieldAttributes),  #634 (line in Coconut source)
                *_commonFieldOptsToArgs(_coconut_case_opts_5.ftVectorFieldCommonOpts)]  #635 (line in Coconut source)


        raise _coconut.NotImplementedError  #602 (line in Coconut source)
else:  #602 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'FTCreateField', "return": 'T.List[T.Any]'})  #602 (line in Coconut source)
    def _createFieldToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        if not _coconut_match_check_5:  #604 (line in Coconut source)
            if _coconut_match_args_len == 1:  #604 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #604 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, FTCreateTextField):  #604 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is FTCreateTextField and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, FTCreateTextField, 'FTCreateTextField', 2)  #604 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #604 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_23[0]  #604 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_23[1]  #604 (line in Coconut source)
                        if not _coconut_match_kwargs:  #604 (line in Coconut source)
                            _coconut_match_check_5 = True  #604 (line in Coconut source)
            if _coconut_match_check_5:  #604 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #604 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #604 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier),  #605 (line in Coconut source)
                    "TEXT",  #606 (line in Coconut source)
                    *option(opts.ftTextFieldWeight, "WEIGHT"),  #607 (line in Coconut source)
                    *flag(opts.ftTextFieldNoStem, "NOSTEM"),  #608 (line in Coconut source)
                    *option(opts.ftTextFieldPhonetic, "PHONETIC"),  #609 (line in Coconut source)
                    *_commonFieldOptsToArgs(opts.ftTextFieldCommonOpts)]  #610 (line in Coconut source)

        if not _coconut_match_check_5:  #612 (line in Coconut source)
            if _coconut_match_args_len == 1:  #612 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #612 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, FTCreateTagField):  #612 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FTCreateTagField and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FTCreateTagField, 'FTCreateTagField', 2)  #612 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #612 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_25[0]  #612 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_25[1]  #612 (line in Coconut source)
                        if not _coconut_match_kwargs:  #612 (line in Coconut source)
                            _coconut_match_check_5 = True  #612 (line in Coconut source)
            if _coconut_match_check_5:  #612 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #612 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #612 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier),  #613 (line in Coconut source)
                    "TAG",  #614 (line in Coconut source)
                    *option(opts.ftTagFieldSeparator, "SEPARATOR"),  #615 (line in Coconut source)
                    *flag(opts.ftTagFieldCaseSensitive, "CASESENSITIVE"),  #616 (line in Coconut source)
                    *_commonFieldOptsToArgs(opts.ftTagFieldCommonOpts)]  #617 (line in Coconut source)

        if not _coconut_match_check_5:  #619 (line in Coconut source)
            if _coconut_match_args_len == 1:  #619 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #619 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, FTCreateNumericField):  #619 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is FTCreateNumericField and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, FTCreateNumericField, 'FTCreateNumericField', 2)  #619 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #619 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_27[0]  #619 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_27[1]  #619 (line in Coconut source)
                        if not _coconut_match_kwargs:  #619 (line in Coconut source)
                            _coconut_match_check_5 = True  #619 (line in Coconut source)
            if _coconut_match_check_5:  #619 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #619 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #619 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier), "NUMERIC", *_commonFieldOptsToArgs(opts)]  #620 (line in Coconut source)

        if not _coconut_match_check_5:  #621 (line in Coconut source)
            if _coconut_match_args_len == 1:  #621 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #621 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FTCreateGeoField):  #621 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is FTCreateGeoField and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, FTCreateGeoField, 'FTCreateGeoField', 2)  #621 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #621 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_29[0]  #621 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_29[1]  #621 (line in Coconut source)
                        if not _coconut_match_kwargs:  #621 (line in Coconut source)
                            _coconut_match_check_5 = True  #621 (line in Coconut source)
            if _coconut_match_check_5:  #621 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #621 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #621 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier), "GEO", *_commonFieldOptsToArgs(opts)]  #622 (line in Coconut source)

        if not _coconut_match_check_5:  #623 (line in Coconut source)
            if _coconut_match_args_len == 1:  #623 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #623 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FTCreateGeoShapeField):  #623 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is FTCreateGeoShapeField and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, FTCreateGeoShapeField, 'FTCreateGeoShapeField', 2)  #623 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #623 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_31[0]  #623 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_31[1]  #623 (line in Coconut source)
                        if not _coconut_match_kwargs:  #623 (line in Coconut source)
                            _coconut_match_check_5 = True  #623 (line in Coconut source)
            if _coconut_match_check_5:  #623 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #623 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #623 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier),  #624 (line in Coconut source)
                    "GEOSHAPE",  #625 (line in Coconut source)
                    *option(opts.ftGeoShapeFieldCoordSystem, "COORD_SYSTEM"),  #626 (line in Coconut source)
                    *_commonFieldOptsToArgs(opts.ftGeoShapeFieldCommonOpts)]  #627 (line in Coconut source)

        if not _coconut_match_check_5:  #629 (line in Coconut source)
            if _coconut_match_args_len == 1:  #629 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #629 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, FTCreateVectorField):  #629 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is FTCreateVectorField and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, FTCreateVectorField, 'FTCreateVectorField', 2)  #629 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #629 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_33[0]  #629 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_33[1]  #629 (line in Coconut source)
                        if not _coconut_match_kwargs:  #629 (line in Coconut source)
                            _coconut_match_check_5 = True  #629 (line in Coconut source)
            if _coconut_match_check_5:  #629 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #629 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #629 (line in Coconut source)

                return [*_fieldIdentifierToArgs(identifier),  #630 (line in Coconut source)
                    "VECTOR",  #631 (line in Coconut source)
                    opts.ftVectorFieldAlgorithm,  #632 (line in Coconut source)
                    len(opts.ftVectorFieldAttributes) * 2,  #633 (line in Coconut source)
                    *flatten(opts.ftVectorFieldAttributes),  #634 (line in Coconut source)
                    *_commonFieldOptsToArgs(opts.ftVectorFieldCommonOpts)]  #635 (line in Coconut source)



        if _coconut_match_check_5 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _createFieldToArgs', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




def _ftCreateOptsToArgs(opts: FTCreateOpts) -> T.List[T.Any]:  #639 (line in Coconut source)
    return [  #640 (line in Coconut source)
        *option(opts.ftCreateOn, "ON"),  #641 (line in Coconut source)
        *option(opts.ftCreateIndexAll, "INDEXALL"),  #642 (line in Coconut source)
        *counted("PREFIX", opts.ftCreatePrefixes),  #643 (line in Coconut source)
        *option(opts.ftCreateFilter, "FILTER"),  #644 (line in Coconut source)
        *option(opts.ftCreateLanguage, "LANGUAGE"),  #645 (line in Coconut source)
        *option(opts.ftCreateLanguageField, "LANGUAGE_FIELD"),  #646 (line in Coconut source)
        *option(opts.ftCreateScore, "SCORE"),  #647 (line in Coconut source)
        *option(opts.ftCreateScoreField, "SCORE_FIELD"),  #648 (line in Coconut source)
        *option(opts.ftCreatePayloadField, "PAYLOAD_FIELD"),  #649 (line in Coconut source)
        *flag(opts.ftCreateMaxTextFields, "MAXTEXTFIELDS"),  #650 (line in Coconut source)
        *option(opts.ftCreateTemporarySeconds, "TEMPORARY"),  #651 (line in Coconut source)
        *flag(opts.ftCreateNoOffsets, "NOOFFSETS"),  #652 (line in Coconut source)
        *flag(opts.ftCreateNoHl, "NOHL"),  #653 (line in Coconut source)
        *flag(opts.ftCreateNoFields, "NOFIELDS"),  #654 (line in Coconut source)
        *flag(opts.ftCreateNoFreqs, "NOFREQS"),  #655 (line in Coconut source)
        *maybe([],  #656 (line in Coconut source)
            lambda words_: ["STOPWORDS", len(words_), *words_],  #658 (line in Coconut source)
            opts.ftCreateStopwords),  #659 (line in Coconut source)
        *flag(opts.ftCreateSkipInitialScan, "SKIPINITIALSCAN")]  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftCreateOptsToArgs)  #639 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def _ftAlterOptsToArgs(opts: FTAlterOpts) -> T.List[T.Any]:  #665 (line in Coconut source)
    return _coconut_tail_call_of(flag)(opts.ftAlterSkipInitialScan, "SKIPINITIALSCAN")  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftAlterOptsToArgs)  #665 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def _ftExplainOptsToArgs(opts: FTExplainOpts) -> T.List[T.Any]:  #669 (line in Coconut source)
    return _coconut_tail_call_of(option)(opts.ftExplainDialect, "DIALECT")  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftExplainOptsToArgs)  #669 (line in Coconut source)


if TYPE_CHECKING:  #673 (line in Coconut source)
    def _returnFieldToArgs(x: FTReturnField) -> T.List[T.Any]:  #673 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #673 (line in Coconut source)
            if _coconut.isinstance(x, FTReturnFieldNamed) or _coconut.isinstance(x, FTReturnFieldAs):  #673 (line in Coconut source)
                pass  #673 (line in Coconut source)
            else:  #673 (line in Coconut source)
                _coconut.match_must_be_total(x)  #673 (line in Coconut source)
        if _coconut.isinstance(x, FTReturnFieldNamed):  #675 (line in Coconut source)
            _coconut_case_identifier_6 = x.name  #675 (line in Coconut source)
            return [_coconut_case_identifier_6,]  #675 (line in Coconut source)
        if _coconut.isinstance(x, FTReturnFieldAs):  #676 (line in Coconut source)
            _coconut_case_identifier_7 = x.name  #676 (line in Coconut source)
            alias = x.alias  #676 (line in Coconut source)
            return [_coconut_case_identifier_7, "AS", alias]  #676 (line in Coconut source)


        raise _coconut.NotImplementedError  #673 (line in Coconut source)
else:  #673 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTReturnField', "return": 'T.List[T.Any]'})  #673 (line in Coconut source)
    def _returnFieldToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        if not _coconut_match_check_6:  #675 (line in Coconut source)
            if _coconut_match_args_len == 1:  #675 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #675 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, FTReturnFieldNamed):  #675 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is FTReturnFieldNamed and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, FTReturnFieldNamed, 'FTReturnFieldNamed', 1)  #675 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #675 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_35[0]  #675 (line in Coconut source)
                        if not _coconut_match_kwargs:  #675 (line in Coconut source)
                            _coconut_match_check_6 = True  #675 (line in Coconut source)
            if _coconut_match_check_6:  #675 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #675 (line in Coconut source)

                return [identifier,]  #675 (line in Coconut source)

        if not _coconut_match_check_6:  #676 (line in Coconut source)
            if _coconut_match_args_len == 1:  #676 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #676 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, FTReturnFieldAs):  #676 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is FTReturnFieldAs and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, FTReturnFieldAs, 'FTReturnFieldAs', 2)  #676 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #676 (line in Coconut source)
                        _coconut_match_set_name_identifier = _coconut_match_temp_37[0]  #676 (line in Coconut source)
                        _coconut_match_set_name_alias = _coconut_match_temp_37[1]  #676 (line in Coconut source)
                        if not _coconut_match_kwargs:  #676 (line in Coconut source)
                            _coconut_match_check_6 = True  #676 (line in Coconut source)
            if _coconut_match_check_6:  #676 (line in Coconut source)
                identifier = _coconut_match_set_name_identifier  #676 (line in Coconut source)
                alias = _coconut_match_set_name_alias  #676 (line in Coconut source)

                return [identifier, "AS", alias]  #676 (line in Coconut source)



        if _coconut_match_check_6 is False:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _returnFieldToArgs', _coconut_match_args, _coconut_match_kwargs)  #673 (line in Coconut source)




def _summarizeOptsToArgs(opts: FTSummarizeOpts) -> T.List[T.Any]:  #679 (line in Coconut source)
    return [  #680 (line in Coconut source)
        "SUMMARIZE",  #681 (line in Coconut source)
        *counted("FIELDS", opts.ftSummarizeFields),  #682 (line in Coconut source)
        *option(opts.ftSummarizeFrags, "FRAGS"),  #683 (line in Coconut source)
        *option(opts.ftSummarizeLen, "LEN"),  #684 (line in Coconut source)
        *option(opts.ftSummarizeSeparator, "SEPARATOR")]  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summarizeOptsToArgs)  #679 (line in Coconut source)


def _highlightOptsToArgs(opts: FTHighlightOpts) -> T.List[T.Any]:  #689 (line in Coconut source)
    return [  #690 (line in Coconut source)
        "HIGHLIGHT",  #691 (line in Coconut source)
        *counted("FIELDS", opts.ftHighlightFields),  #692 (line in Coconut source)
        *pair(opts.ftHighlightTags, "TAGS")]  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_highlightOptsToArgs)  #689 (line in Coconut source)


def _numericFilterToArgs(opts: FTNumericFilter) -> T.List[T.Any]:  #697 (line in Coconut source)
    return [  #698 (line in Coconut source)
        "FILTER",  #699 (line in Coconut source)
        opts.ftNumericFilterField,  #700 (line in Coconut source)
        opts.ftNumericFilterMin,  #701 (line in Coconut source)
        opts.ftNumericFilterMax]  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numericFilterToArgs)  #697 (line in Coconut source)


def _geoFilterToArgs(opts: FTGeoFilter) -> T.List[T.Any]:  #706 (line in Coconut source)
    return [  #707 (line in Coconut source)
        "GEOFILTER",  #708 (line in Coconut source)
        opts.ftGeoFilterField,  #709 (line in Coconut source)
        opts.ftGeoFilterLongitude,  #710 (line in Coconut source)
        opts.ftGeoFilterLatitude,  #711 (line in Coconut source)
        opts.ftGeoFilterRadius,  #712 (line in Coconut source)
        opts.ftGeoFilterUnit]  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_geoFilterToArgs)  #706 (line in Coconut source)


def _sortByToArgs(opts: FTSortBy) -> T.List[T.Any]:  #717 (line in Coconut source)
    return ["SORTBY", opts.ftSortByField, *option(opts.ftSortByOrder)]  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sortByToArgs)  #717 (line in Coconut source)


def _ftSearchOptsToArgs(opts: FTSearchOpts) -> T.List[T.Any]:  #721 (line in Coconut source)
    return [  #722 (line in Coconut source)
        *flag(opts.ftSearchContentMode == FTSearchReturnIdsOnly(), "NOCONTENT"),  #723 (line in Coconut source)
        *flag(opts.ftSearchVerbatim, "VERBATIM"),  #724 (line in Coconut source)
        *flag(opts.ftSearchNoStopWords, "NOSTOPWORDS"),  #725 (line in Coconut source)
        *searchScoresToArgs(opts.ftSearchScoreMode),  #726 (line in Coconut source)
        *flag(opts.ftSearchPayloadMode == FTSearchWithPayloads(), "WITHPAYLOADS"),  #727 (line in Coconut source)
        *flag(opts.ftSearchSortKeysMode == FTSearchWithSortKeys(), "WITHSORTKEYS"),  #728 (line in Coconut source)
        *flatten(map(_numericFilterToArgs, opts.ftSearchNumericFilters)),  #729 (line in Coconut source)
        *flatten(map(_geoFilterToArgs, opts.ftSearchGeoFilters)),  #730 (line in Coconut source)
        *counted("INKEYS", opts.ftSearchInKeys),  #731 (line in Coconut source)
        *counted("INFIELDS", opts.ftSearchInFields),  #732 (line in Coconut source)
        # (this is how many arguments there are, rather than fields)
        *counted(  #734 (line in Coconut source)
            "RETURN", [*flatten(map(_returnFieldToArgs, opts.ftSearchReturnFields)),]),  #735 (line in Coconut source)
        *maybe([], _summarizeOptsToArgs, opts.ftSearchSummarize),  #737 (line in Coconut source)
        *maybe([], _highlightOptsToArgs, opts.ftSearchHighlight),  #738 (line in Coconut source)
        *option(opts.ftSearchSlop, "SLOP"),  #739 (line in Coconut source)
        *option(opts.ftSearchTimeout, "TIMEOUT"),  #740 (line in Coconut source)
        *flag(opts.ftSearchInOrder, "INORDER"),  #741 (line in Coconut source)
        *option(opts.ftSearchLanguage, "LANGUAGE"),  #742 (line in Coconut source)
        *option(opts.ftSearchExpander, "EXPANDER"),  #743 (line in Coconut source)
        *option(opts.ftSearchScorer, "SCORER"),  #744 (line in Coconut source)
        *option(opts.ftSearchPayload, "PAYLOAD"),  #745 (line in Coconut source)
        *maybe([], _sortByToArgs, opts.ftSearchSortBy),  #746 (line in Coconut source)
        *pair(opts.ftSearchLimit, "LIMIT"),  #747 (line in Coconut source)
        *counted("PARAMS", [*flatten(opts.ftSearchParams),]),  #748 (line in Coconut source)
        *option(opts.ftSearchDialect, "DIALECT")]  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftSearchOptsToArgs)  #721 (line in Coconut source)


if TYPE_CHECKING:  #753 (line in Coconut source)
    def searchScoresToArgs(mode: FTSearchScoreMode) -> T.List[T.Any]:  #753 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #753 (line in Coconut source)
            if _coconut.isinstance(mode, FTSearchNoScores) or _coconut.isinstance(mode, FTSearchWithScores) or _coconut.isinstance(mode, FTSearchWithExplainScore):  #753 (line in Coconut source)
                pass  #753 (line in Coconut source)
            else:  #753 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #753 (line in Coconut source)
        if _coconut.isinstance(mode, FTSearchNoScores):  #755 (line in Coconut source)
            return []  #755 (line in Coconut source)
        if _coconut.isinstance(mode, FTSearchWithScores):  #756 (line in Coconut source)
            return ["WITHSCORES",]  #756 (line in Coconut source)
        if _coconut.isinstance(mode, FTSearchWithExplainScore):  #757 (line in Coconut source)
            return ["WITHSCORES", "EXPLAINSCORE"]  #757 (line in Coconut source)


        raise _coconut.NotImplementedError  #753 (line in Coconut source)
else:  #753 (line in Coconut source)
    @_coconut_match_params('1 mode', {"mode": 'FTSearchScoreMode', "return": 'T.List[T.Any]'})  #753 (line in Coconut source)
    def searchScoresToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #753 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #753 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #753 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #753 (line in Coconut source)
        if not _coconut_match_check_7:  #755 (line in Coconut source)
            if _coconut_match_args_len == 1:  #755 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #755 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, FTSearchNoScores):  #755 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is FTSearchNoScores and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, FTSearchNoScores, 'FTSearchNoScores', 0)  #755 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #755 (line in Coconut source)
                        if not _coconut_match_kwargs:  #755 (line in Coconut source)
                            _coconut_match_check_7 = True  #755 (line in Coconut source)
            if _coconut_match_check_7:  #755 (line in Coconut source)

                return []  #755 (line in Coconut source)

        if not _coconut_match_check_7:  #756 (line in Coconut source)
            if _coconut_match_args_len == 1:  #756 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #756 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, FTSearchWithScores):  #756 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is FTSearchWithScores and _coconut.len(_coconut_match_temp_40) == 0 else _coconut_match_data_fields(_coconut_match_temp_40, FTSearchWithScores, 'FTSearchWithScores', 0)  #756 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #756 (line in Coconut source)
                        if not _coconut_match_kwargs:  #756 (line in Coconut source)
                            _coconut_match_check_7 = True  #756 (line in Coconut source)
            if _coconut_match_check_7:  #756 (line in Coconut source)

                return ["WITHSCORES",]  #756 (line in Coconut source)

        if not _coconut_match_check_7:  #757 (line in Coconut source)
            if _coconut_match_args_len == 1:  #757 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #757 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, FTSearchWithExplainScore):  #757 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is FTSearchWithExplainScore and _coconut.len(_coconut_match_temp_42) == 0 else _coconut_match_data_fields(_coconut_match_temp_42, FTSearchWithExplainScore, 'FTSearchWithExplainScore', 0)  #757 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #757 (line in Coconut source)
                        if not _coconut_match_kwargs:  #757 (line in Coconut source)
                            _coconut_match_check_7 = True  #757 (line in Coconut source)
            if _coconut_match_check_7:  #757 (line in Coconut source)

                return ["WITHSCORES", "EXPLAINSCORE"]  #757 (line in Coconut source)



        if _coconut_match_check_7 is False:  #753 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def searchScoresToArgs', _coconut_match_args, _coconut_match_kwargs)  #753 (line in Coconut source)




if TYPE_CHECKING:  #760 (line in Coconut source)
    def _aggregateLoadToArgs(x: FTAggregateLoad) -> T.List[T.Any]:  #760 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #760 (line in Coconut source)
            if _coconut.isinstance(x, FTAggregateLoadAll) or _coconut.isinstance(x, FTAggregateLoadFields):  #760 (line in Coconut source)
                pass  #760 (line in Coconut source)
            else:  #760 (line in Coconut source)
                _coconut.match_must_be_total(x)  #760 (line in Coconut source)
        if _coconut.isinstance(x, FTAggregateLoadAll):  #762 (line in Coconut source)
            return ["LOAD", "*"]  #762 (line in Coconut source)
        if _coconut.isinstance(x, FTAggregateLoadFields):  #763 (line in Coconut source)
            fields = x.x  #763 (line in Coconut source)
            return ["LOAD", len(fields), *fields]  #763 (line in Coconut source)


        raise _coconut.NotImplementedError  #760 (line in Coconut source)
else:  #760 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTAggregateLoad', "return": 'T.List[T.Any]'})  #760 (line in Coconut source)
    def _aggregateLoadToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #760 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #760 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #760 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #760 (line in Coconut source)
        if not _coconut_match_check_8:  #762 (line in Coconut source)
            if _coconut_match_args_len == 1:  #762 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #762 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, FTAggregateLoadAll):  #762 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is FTAggregateLoadAll and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, FTAggregateLoadAll, 'FTAggregateLoadAll', 0)  #762 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #762 (line in Coconut source)
                        if not _coconut_match_kwargs:  #762 (line in Coconut source)
                            _coconut_match_check_8 = True  #762 (line in Coconut source)
            if _coconut_match_check_8:  #762 (line in Coconut source)

                return ["LOAD", "*"]  #762 (line in Coconut source)

        if not _coconut_match_check_8:  #763 (line in Coconut source)
            if _coconut_match_args_len == 1:  #763 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #763 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, FTAggregateLoadFields):  #763 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is FTAggregateLoadFields and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, FTAggregateLoadFields, 'FTAggregateLoadFields', 1)  #763 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #763 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_47[0]  #763 (line in Coconut source)
                        if not _coconut_match_kwargs:  #763 (line in Coconut source)
                            _coconut_match_check_8 = True  #763 (line in Coconut source)
            if _coconut_match_check_8:  #763 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #763 (line in Coconut source)

                return ["LOAD", len(fields), *fields]  #763 (line in Coconut source)



        if _coconut_match_check_8 is False:  #760 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aggregateLoadToArgs', _coconut_match_args, _coconut_match_kwargs)  #760 (line in Coconut source)




def _sortPropertyToArgs(opts: FTSortProperty) -> T.List[T.Any]:  #766 (line in Coconut source)
    return [opts.ftSortPropertyName, *option(opts.ftSortPropertyOrder)]  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sortPropertyToArgs)  #766 (line in Coconut source)


if TYPE_CHECKING:  #770 (line in Coconut source)
    def _aggregateSortByToArgs(sort_by: (_coconut.typing.Tuple[_coconut.typing.Sequence[FTSortProperty], Maybe[int]])) -> T.List[T.Any]:  #770 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #770 (line in Coconut source)
            if _coconut.isinstance(sort_by, _coconut.tuple) and _coconut.len(sort_by) == 2:  #770 (line in Coconut source)
                pass  #770 (line in Coconut source)
            else:  #770 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(sort_by, sort_by if not _coconut.isinstance(sort_by, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #770 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((sort_by,)))  #772 (line in Coconut source)
        if _coconut.isinstance(sort_by, _coconut.abc.Sequence) and _coconut.len(sort_by) == 2:  #772 (line in Coconut source)
            properties = sort_by[0]  # pyright: ignore[reportGeneralTypeIssues]  #772 (line in Coconut source)
            most = sort_by[1]  # pyright: ignore[reportGeneralTypeIssues]  #772 (line in Coconut source)
            # (this is how many arguments there are, rather than properties)
            return [*counted("SORTBY", [*flatten(map(_sortPropertyToArgs, properties)),]),  #774 (line in Coconut source)
                *option(most, "MAX")]  #775 (line in Coconut source)


        raise _coconut.NotImplementedError  #770 (line in Coconut source)
else:  #770 (line in Coconut source)
    @_coconut_match_params('1 sort_by', {"sort_by": '(_coconut.typing.Tuple[_coconut.typing.Sequence[FTSortProperty], Maybe[int]])', "return": 'T.List[T.Any]'})  #770 (line in Coconut source)
    def _aggregateSortByToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #770 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #770 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #770 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #770 (line in Coconut source)
        if not _coconut_match_check_9:  #772 (line in Coconut source)
            if _coconut_match_args_len == 1:  #772 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #772 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2):  #772 (line in Coconut source)
                    _coconut_match_set_name_properties = _coconut_match_temp_48[0]  #772 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_temp_48[1]  #772 (line in Coconut source)
                    if not _coconut_match_kwargs:  #772 (line in Coconut source)
                        _coconut_match_check_9 = True  #772 (line in Coconut source)
            if _coconut_match_check_9:  #772 (line in Coconut source)
                properties = _coconut_match_set_name_properties  #772 (line in Coconut source)
                most = _coconut_match_set_name_most  #772 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #772 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((properties, most))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #772 (line in Coconut source)

                return [*counted("SORTBY", [*flatten(map(_sortPropertyToArgs, properties)),]),  #774 (line in Coconut source)
                    *option(most, "MAX")]  #775 (line in Coconut source)



        if _coconut_match_check_9 is False:  #770 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aggregateSortByToArgs', _coconut_match_args, _coconut_match_kwargs)  #770 (line in Coconut source)




def _reduceToArgs(opts: FTReduce) -> T.List[T.Any]:  #779 (line in Coconut source)
    return [  #780 (line in Coconut source)
        "REDUCE",  #781 (line in Coconut source)
        opts.ftReduceFunction,  #782 (line in Coconut source)
        len(opts.ftReduceArgs),  #783 (line in Coconut source)
        *opts.ftReduceArgs,  #784 (line in Coconut source)
        *option(opts.ftReduceAlias, "AS")]  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduceToArgs)  #779 (line in Coconut source)


def _groupByToArgs(opts: FTGroupBy) -> T.List[T.Any]:  #789 (line in Coconut source)
    return [  #790 (line in Coconut source)
        "GROUPBY",  #791 (line in Coconut source)
        len(opts.ftGroupByProperties),  #792 (line in Coconut source)
        *opts.ftGroupByProperties,  #793 (line in Coconut source)
        *flatten(map(_reduceToArgs, opts.ftGroupByReducers))]  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groupByToArgs)  #789 (line in Coconut source)


def _applyToArgs(opts: FTApply) -> T.List[T.Any]:  #798 (line in Coconut source)
    return ["APPLY", opts.ftApplyExpression, *option(opts.ftApplyAlias, "AS")]  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applyToArgs)  #798 (line in Coconut source)


def _cursorOptsToArgs(opts: FTCursorOpts) -> T.List[T.Any]:  #802 (line in Coconut source)
    return [  #803 (line in Coconut source)
        "WITHCURSOR",  #804 (line in Coconut source)
        *option(opts.ftCursorCount, "COUNT"),  #805 (line in Coconut source)
        *option(opts.ftCursorMaxIdle, "MAXIDLE")]  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cursorOptsToArgs)  #802 (line in Coconut source)


def _ftAggregateOptsToArgs(opts: FTAggregateOpts) -> T.List[T.Any]:  #810 (line in Coconut source)
    return [  #811 (line in Coconut source)
        *flag(opts.ftAggregateVerbatim, "VERBATIM"),  #812 (line in Coconut source)
        *maybe([], _aggregateLoadToArgs, opts.ftAggregateLoad),  #813 (line in Coconut source)
        *option(opts.ftAggregateTimeout, "TIMEOUT"),  #814 (line in Coconut source)
        *flatten(map(_groupByToArgs, opts.ftAggregateGroupBy)),  #815 (line in Coconut source)
        *maybe([], _aggregateSortByToArgs, opts.ftAggregateSortBy),  #816 (line in Coconut source)
        *flatten(map(_applyToArgs, opts.ftAggregateApply)),  #817 (line in Coconut source)
        *pair(opts.ftAggregateLimit, "LIMIT"),  #818 (line in Coconut source)
        *option(opts.ftAggregateFilter, "FILTER"),  #819 (line in Coconut source)
        *maybe([], _cursorOptsToArgs, opts.ftAggregateCursor),  #820 (line in Coconut source)
        *counted("PARAMS", [*flatten(opts.ftAggregateParams),]),  #821 (line in Coconut source)
        *option(opts.ftAggregateDialect, "DIALECT")]  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftAggregateOptsToArgs)  #810 (line in Coconut source)


if TYPE_CHECKING:  #826 (line in Coconut source)
    def _hybridVectorQueryToArgs(query: FTHybridVectorQuery) -> T.List[T.Any]:  #826 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #826 (line in Coconut source)
            if _coconut.isinstance(query, FTHybridKnn) or _coconut.isinstance(query, FTHybridRange):  #826 (line in Coconut source)
                pass  #826 (line in Coconut source)
            else:  #826 (line in Coconut source)
                _coconut.match_must_be_total(query)  #826 (line in Coconut source)
        if _coconut.isinstance(query, FTHybridKnn):  #828 (line in Coconut source)
            _coconut_case_most_0 = query.ftHybridKnnCount  #829 (line in Coconut source)
            k = query.ftHybridKnnK  #829 (line in Coconut source)
            efRuntime = query.ftHybridKnnEfRuntime  #829 (line in Coconut source)
            _coconut_case_yieldScoreAs_0 = query.ftHybridKnnYieldScoreAs  #829 (line in Coconut source)
            return ["KNN",  #829 (line in Coconut source)
                _coconut_case_most_0,  #830 (line in Coconut source)
                "K",  #831 (line in Coconut source)
                k,  #832 (line in Coconut source)
                *option(efRuntime, "EF_RUNTIME"),  #833 (line in Coconut source)
                *option(_coconut_case_yieldScoreAs_0, "YIELD_SCORE_AS")]  #834 (line in Coconut source)
        if _coconut.isinstance(query, FTHybridRange):  #836 (line in Coconut source)
            _coconut_case_most_1 = query.ftHybridRangeCount  #837 (line in Coconut source)
            radius = query.ftHybridRangeRadius  #837 (line in Coconut source)
            epsilon = query.ftHybridRangeEpsilon  #837 (line in Coconut source)
            _coconut_case_yieldScoreAs_1 = query.ftHybridRangeYieldScoreAs  #837 (line in Coconut source)
            return ["RANGE",  #837 (line in Coconut source)
                _coconut_case_most_1,  #838 (line in Coconut source)
                "RADIUS",  #839 (line in Coconut source)
                radius,  #840 (line in Coconut source)
                *option(epsilon, "EPSILON"),  #841 (line in Coconut source)
                *option(_coconut_case_yieldScoreAs_1, "YIELD_SCORE_AS")]  #842 (line in Coconut source)


        raise _coconut.NotImplementedError  #826 (line in Coconut source)
else:  #826 (line in Coconut source)
    @_coconut_match_params('1 query', {"query": 'FTHybridVectorQuery', "return": 'T.List[T.Any]'})  #826 (line in Coconut source)
    def _hybridVectorQueryToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #826 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #826 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #826 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #826 (line in Coconut source)
        if not _coconut_match_check_10:  #828 (line in Coconut source)
            if _coconut_match_args_len == 1:  #828 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #828 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, FTHybridKnn):  #828 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is FTHybridKnn and _coconut.len(_coconut_match_temp_49) == 4 else _coconut_match_data_fields(_coconut_match_temp_49, FTHybridKnn, 'FTHybridKnn', 4)  #828 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #828 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_50[0]  #828 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_50[1]  #828 (line in Coconut source)
                        _coconut_match_set_name_efRuntime = _coconut_match_temp_50[2]  #828 (line in Coconut source)
                        _coconut_match_set_name_yieldScoreAs = _coconut_match_temp_50[3]  #828 (line in Coconut source)
                        if not _coconut_match_kwargs:  #828 (line in Coconut source)
                            _coconut_match_check_10 = True  #828 (line in Coconut source)
            if _coconut_match_check_10:  #828 (line in Coconut source)
                most = _coconut_match_set_name_most  #828 (line in Coconut source)
                k = _coconut_match_set_name_k  #828 (line in Coconut source)
                efRuntime = _coconut_match_set_name_efRuntime  #828 (line in Coconut source)
                yieldScoreAs = _coconut_match_set_name_yieldScoreAs  #828 (line in Coconut source)

                return ["KNN",  #829 (line in Coconut source)
                    most,  #830 (line in Coconut source)
                    "K",  #831 (line in Coconut source)
                    k,  #832 (line in Coconut source)
                    *option(efRuntime, "EF_RUNTIME"),  #833 (line in Coconut source)
                    *option(yieldScoreAs, "YIELD_SCORE_AS")]  #834 (line in Coconut source)

        if not _coconut_match_check_10:  #836 (line in Coconut source)
            if _coconut_match_args_len == 1:  #836 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #836 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, FTHybridRange):  #836 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is FTHybridRange and _coconut.len(_coconut_match_temp_51) == 4 else _coconut_match_data_fields(_coconut_match_temp_51, FTHybridRange, 'FTHybridRange', 4)  #836 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #836 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_52[0]  #836 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_52[1]  #836 (line in Coconut source)
                        _coconut_match_set_name_epsilon = _coconut_match_temp_52[2]  #836 (line in Coconut source)
                        _coconut_match_set_name_yieldScoreAs = _coconut_match_temp_52[3]  #836 (line in Coconut source)
                        if not _coconut_match_kwargs:  #836 (line in Coconut source)
                            _coconut_match_check_10 = True  #836 (line in Coconut source)
            if _coconut_match_check_10:  #836 (line in Coconut source)
                most = _coconut_match_set_name_most  #836 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #836 (line in Coconut source)
                epsilon = _coconut_match_set_name_epsilon  #836 (line in Coconut source)
                yieldScoreAs = _coconut_match_set_name_yieldScoreAs  #836 (line in Coconut source)

                return ["RANGE",  #837 (line in Coconut source)
                    most,  #838 (line in Coconut source)
                    "RADIUS",  #839 (line in Coconut source)
                    radius,  #840 (line in Coconut source)
                    *option(epsilon, "EPSILON"),  #841 (line in Coconut source)
                    *option(yieldScoreAs, "YIELD_SCORE_AS")]  #842 (line in Coconut source)



        if _coconut_match_check_10 is False:  #826 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hybridVectorQueryToArgs', _coconut_match_args, _coconut_match_kwargs)  #826 (line in Coconut source)




def _hybridSearchClauseToArgs(opts: FTHybridSearchClause) -> T.List[T.Any]:  #846 (line in Coconut source)
    return [  #847 (line in Coconut source)
        "SEARCH",  #848 (line in Coconut source)
        opts.ftHybridSearchQuery,  #849 (line in Coconut source)
        *option(opts.ftHybridSearchScorer, "SCORER"),  #850 (line in Coconut source)
        *option(opts.ftHybridSearchYieldScoreAs, "YIELD_SCORE_AS")]  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hybridSearchClauseToArgs)  #846 (line in Coconut source)


def _hybridVSimClauseToArgs(opts: FTHybridVSimClause) -> T.List[T.Any]:  #855 (line in Coconut source)
    return [  #856 (line in Coconut source)
        "VSIM",  #857 (line in Coconut source)
        opts.ftHybridVSimField,  #858 (line in Coconut source)
        opts.ftHybridVSimVector,  #859 (line in Coconut source)
        *maybe([], _hybridVectorQueryToArgs, opts.ftHybridVSimQuery),  #860 (line in Coconut source)
        *option(opts.ftHybridVSimFilter, "FILTER")]  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hybridVSimClauseToArgs)  #855 (line in Coconut source)


if TYPE_CHECKING:  #865 (line in Coconut source)
    def _hybridCombineToArgs(combine: FTHybridCombine) -> T.List[T.Any]:  #865 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #865 (line in Coconut source)
            if _coconut.isinstance(combine, FTHybridCombineRRF) or _coconut.isinstance(combine, FTHybridCombineLinear):  #865 (line in Coconut source)
                pass  #865 (line in Coconut source)
            else:  #865 (line in Coconut source)
                _coconut.match_must_be_total(combine)  #865 (line in Coconut source)
        if _coconut.isinstance(combine, FTHybridCombineRRF):  #867 (line in Coconut source)
            _coconut_case_most_2 = combine.ftHybridRrfCount  #868 (line in Coconut source)
            constant = combine.ftHybridRrfConstant  #868 (line in Coconut source)
            _coconut_case_window_0 = combine.ftHybridRrfWindow  #868 (line in Coconut source)
            _coconut_case_yieldScoreAs_2 = combine.ftHybridRrfYieldScoreAs  #868 (line in Coconut source)
            return ["COMBINE",  #868 (line in Coconut source)
                "RRF",  #869 (line in Coconut source)
                _coconut_case_most_2,  #870 (line in Coconut source)
                *option(constant, "CONSTANT"),  #871 (line in Coconut source)
                *option(_coconut_case_window_0, "WINDOW"),  #872 (line in Coconut source)
                *option(_coconut_case_yieldScoreAs_2, "YIELD_SCORE_AS")]  #873 (line in Coconut source)
        if _coconut.isinstance(combine, FTHybridCombineLinear):  #875 (line in Coconut source)
            _coconut_case_most_3 = combine.ftHybridLinearCount  #875 (line in Coconut source)
            alphaBeta = combine.ftHybridLinearAlphaBeta  #875 (line in Coconut source)
            _coconut_case_window_1 = combine.ftHybridLinearWindow  #875 (line in Coconut source)
            _coconut_case_yieldScoreAs_3 = combine.ftHybridLinearYieldScoreAs  #875 (line in Coconut source)
            if TYPE_CHECKING:  #875 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(["ALPHA", alpha, "BETA", beta]) for [alpha, beta] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #879 (line in Coconut source)
            else:  #875 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #875 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #875 (line in Coconut source)
                    if TYPE_CHECKING:  #875 (line in Coconut source)
                        _coconut_match_set_name_alpha = _coconut.unmatched  #875 (line in Coconut source)
                        _coconut_match_set_name_beta = _coconut.unmatched  #875 (line in Coconut source)
                        alpha = _coconut.unmatched  #879 (line in Coconut source)
                        beta = _coconut.unmatched  #879 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #879 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #875 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #875 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #875 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2)):  #875 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                    _coconut_match_set_name_alpha = _coconut_match_temp_53[0]  #875 (line in Coconut source)
                    _coconut_match_set_name_beta = _coconut_match_temp_53[1]  #875 (line in Coconut source)
                    if _coconut_match_kwargs:  #875 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                    alpha = _coconut_match_set_name_alpha  #875 (line in Coconut source)
                    beta = _coconut_match_set_name_beta  #875 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #875 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((alpha, beta))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #875 (line in Coconut source)
                    return ["ALPHA", alpha, "BETA", beta]  #879 (line in Coconut source)

            return ["COMBINE",  #876 (line in Coconut source)
                "LINEAR",  #877 (line in Coconut source)
                _coconut_case_most_3,  #878 (line in Coconut source)
                *maybe([], (((lambda _coconut_lambda_arg_0: ([(["ALPHA", alpha, "BETA", beta]) for [alpha, beta] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), alphaBeta),  #879 (line in Coconut source)
                *option(_coconut_case_window_1, "WINDOW"),  #880 (line in Coconut source)
                *option(_coconut_case_yieldScoreAs_3, "YIELD_SCORE_AS")]  #881 (line in Coconut source)


        raise _coconut.NotImplementedError  #865 (line in Coconut source)
else:  #865 (line in Coconut source)
    @_coconut_match_params('1 combine', {"combine": 'FTHybridCombine', "return": 'T.List[T.Any]'})  #865 (line in Coconut source)
    def _hybridCombineToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #865 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #865 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #865 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #865 (line in Coconut source)
        if not _coconut_match_check_11:  #867 (line in Coconut source)
            if _coconut_match_args_len == 1:  #867 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #867 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, FTHybridCombineRRF):  #867 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is FTHybridCombineRRF and _coconut.len(_coconut_match_temp_54) == 4 else _coconut_match_data_fields(_coconut_match_temp_54, FTHybridCombineRRF, 'FTHybridCombineRRF', 4)  #867 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #867 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_55[0]  #867 (line in Coconut source)
                        _coconut_match_set_name_constant = _coconut_match_temp_55[1]  #867 (line in Coconut source)
                        _coconut_match_set_name_window = _coconut_match_temp_55[2]  #867 (line in Coconut source)
                        _coconut_match_set_name_yieldScoreAs = _coconut_match_temp_55[3]  #867 (line in Coconut source)
                        if not _coconut_match_kwargs:  #867 (line in Coconut source)
                            _coconut_match_check_11 = True  #867 (line in Coconut source)
            if _coconut_match_check_11:  #867 (line in Coconut source)
                most = _coconut_match_set_name_most  #867 (line in Coconut source)
                constant = _coconut_match_set_name_constant  #867 (line in Coconut source)
                window = _coconut_match_set_name_window  #867 (line in Coconut source)
                yieldScoreAs = _coconut_match_set_name_yieldScoreAs  #867 (line in Coconut source)

                return ["COMBINE",  #868 (line in Coconut source)
                    "RRF",  #869 (line in Coconut source)
                    most,  #870 (line in Coconut source)
                    *option(constant, "CONSTANT"),  #871 (line in Coconut source)
                    *option(window, "WINDOW"),  #872 (line in Coconut source)
                    *option(yieldScoreAs, "YIELD_SCORE_AS")]  #873 (line in Coconut source)

        if not _coconut_match_check_11:  #875 (line in Coconut source)
            if _coconut_match_args_len == 1:  #875 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #875 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, FTHybridCombineLinear):  #875 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is FTHybridCombineLinear and _coconut.len(_coconut_match_temp_56) == 4 else _coconut_match_data_fields(_coconut_match_temp_56, FTHybridCombineLinear, 'FTHybridCombineLinear', 4)  #875 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #875 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_temp_57[0]  #875 (line in Coconut source)
                        _coconut_match_set_name_alphaBeta = _coconut_match_temp_57[1]  #875 (line in Coconut source)
                        _coconut_match_set_name_window = _coconut_match_temp_57[2]  #875 (line in Coconut source)
                        _coconut_match_set_name_yieldScoreAs = _coconut_match_temp_57[3]  #875 (line in Coconut source)
                        if not _coconut_match_kwargs:  #875 (line in Coconut source)
                            _coconut_match_check_11 = True  #875 (line in Coconut source)
            if _coconut_match_check_11:  #875 (line in Coconut source)
                most = _coconut_match_set_name_most  #875 (line in Coconut source)
                alphaBeta = _coconut_match_set_name_alphaBeta  #875 (line in Coconut source)
                window = _coconut_match_set_name_window  #875 (line in Coconut source)
                yieldScoreAs = _coconut_match_set_name_yieldScoreAs  #875 (line in Coconut source)

                if TYPE_CHECKING:  #875 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(["ALPHA", alpha, "BETA", beta]) for [alpha, beta] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #879 (line in Coconut source)
                else:  #875 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #875 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #875 (line in Coconut source)
                        if TYPE_CHECKING:  #875 (line in Coconut source)
                            _coconut_match_set_name_alpha = _coconut.unmatched  #875 (line in Coconut source)
                            _coconut_match_set_name_beta = _coconut.unmatched  #875 (line in Coconut source)
                            alpha = _coconut.unmatched  #879 (line in Coconut source)
                            beta = _coconut.unmatched  #879 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #879 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #875 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #875 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[0]  #875 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 2)):  #875 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                        _coconut_match_set_name_alpha = _coconut_match_temp_53[0]  #875 (line in Coconut source)
                        _coconut_match_set_name_beta = _coconut_match_temp_53[1]  #875 (line in Coconut source)
                        if _coconut_match_kwargs:  #875 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((alpha, beta))', _coconut_match_args, _coconut_match_kwargs)  #875 (line in Coconut source)
                        alpha = _coconut_match_set_name_alpha  #875 (line in Coconut source)
                        beta = _coconut_match_set_name_beta  #875 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #875 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((alpha, beta))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #875 (line in Coconut source)
                        return ["ALPHA", alpha, "BETA", beta]  #879 (line in Coconut source)

                return ["COMBINE",  #876 (line in Coconut source)
                    "LINEAR",  #877 (line in Coconut source)
                    most,  #878 (line in Coconut source)
                    *maybe([], (((lambda _coconut_lambda_arg_0: ([(["ALPHA", alpha, "BETA", beta]) for [alpha, beta] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), alphaBeta),  #879 (line in Coconut source)
                    *option(window, "WINDOW"),  #880 (line in Coconut source)
                    *option(yieldScoreAs, "YIELD_SCORE_AS")]  #881 (line in Coconut source)



        if _coconut_match_check_11 is False:  #865 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hybridCombineToArgs', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)




if TYPE_CHECKING:  #885 (line in Coconut source)
    def _hybridSortToArgs(x: FTHybridSort) -> T.List[T.Any]:  #885 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #885 (line in Coconut source)
            if _coconut.isinstance(x, FTHybridNoSort) or _coconut.isinstance(x, FTHybridSortBy):  #885 (line in Coconut source)
                pass  #885 (line in Coconut source)
            else:  #885 (line in Coconut source)
                _coconut.match_must_be_total(x)  #885 (line in Coconut source)
        if _coconut.isinstance(x, FTHybridNoSort):  #887 (line in Coconut source)
            return ["NOSORT",]  #887 (line in Coconut source)
        if _coconut.isinstance(x, FTHybridSortBy):  #888 (line in Coconut source)
            field = x.name  #888 (line in Coconut source)
            order = x.order  #888 (line in Coconut source)
            return ["SORTBY", field, *option(order)]  #889 (line in Coconut source)


        raise _coconut.NotImplementedError  #885 (line in Coconut source)
else:  #885 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTHybridSort', "return": 'T.List[T.Any]'})  #885 (line in Coconut source)
    def _hybridSortToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #885 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #885 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #885 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #885 (line in Coconut source)
        if not _coconut_match_check_12:  #887 (line in Coconut source)
            if _coconut_match_args_len == 1:  #887 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #887 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, FTHybridNoSort):  #887 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is FTHybridNoSort and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, FTHybridNoSort, 'FTHybridNoSort', 0)  #887 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #887 (line in Coconut source)
                        if not _coconut_match_kwargs:  #887 (line in Coconut source)
                            _coconut_match_check_12 = True  #887 (line in Coconut source)
            if _coconut_match_check_12:  #887 (line in Coconut source)

                return ["NOSORT",]  #887 (line in Coconut source)

        if not _coconut_match_check_12:  #888 (line in Coconut source)
            if _coconut_match_args_len == 1:  #888 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #888 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, FTHybridSortBy):  #888 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is FTHybridSortBy and _coconut.len(_coconut_match_temp_60) == 2 else _coconut_match_data_fields(_coconut_match_temp_60, FTHybridSortBy, 'FTHybridSortBy', 2)  #888 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #888 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_61[0]  #888 (line in Coconut source)
                        _coconut_match_set_name_order = _coconut_match_temp_61[1]  #888 (line in Coconut source)
                        if not _coconut_match_kwargs:  #888 (line in Coconut source)
                            _coconut_match_check_12 = True  #888 (line in Coconut source)
            if _coconut_match_check_12:  #888 (line in Coconut source)
                field = _coconut_match_set_name_field  #888 (line in Coconut source)
                order = _coconut_match_set_name_order  #888 (line in Coconut source)

                return ["SORTBY", field, *option(order)]  #889 (line in Coconut source)



        if _coconut_match_check_12 is False:  #885 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hybridSortToArgs', _coconut_match_args, _coconut_match_kwargs)  #885 (line in Coconut source)




if TYPE_CHECKING:  #893 (line in Coconut source)
    def _hybridLoadToArgs(x: FTHybridLoad) -> T.List[T.Any]:  #893 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_13() -> None:  #893 (line in Coconut source)
            if _coconut.isinstance(x, FTHybridLoadAll) or _coconut.isinstance(x, FTHybridLoadFields):  #893 (line in Coconut source)
                pass  #893 (line in Coconut source)
            else:  #893 (line in Coconut source)
                _coconut.match_must_be_total(x)  #893 (line in Coconut source)
        if _coconut.isinstance(x, FTHybridLoadAll):  #895 (line in Coconut source)
            return ["LOAD", "*"]  #895 (line in Coconut source)
        if _coconut.isinstance(x, FTHybridLoadFields):  #896 (line in Coconut source)
            fields = x.x  #896 (line in Coconut source)
            return ["LOAD", len(fields), *fields]  #896 (line in Coconut source)


        raise _coconut.NotImplementedError  #893 (line in Coconut source)
else:  #893 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTHybridLoad', "return": 'T.List[T.Any]'})  #893 (line in Coconut source)
    def _hybridLoadToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #893 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #893 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #893 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #893 (line in Coconut source)
        if not _coconut_match_check_13:  #895 (line in Coconut source)
            if _coconut_match_args_len == 1:  #895 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #895 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, FTHybridLoadAll):  #895 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is FTHybridLoadAll and _coconut.len(_coconut_match_temp_62) == 0 else _coconut_match_data_fields(_coconut_match_temp_62, FTHybridLoadAll, 'FTHybridLoadAll', 0)  #895 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #895 (line in Coconut source)
                        if not _coconut_match_kwargs:  #895 (line in Coconut source)
                            _coconut_match_check_13 = True  #895 (line in Coconut source)
            if _coconut_match_check_13:  #895 (line in Coconut source)

                return ["LOAD", "*"]  #895 (line in Coconut source)

        if not _coconut_match_check_13:  #896 (line in Coconut source)
            if _coconut_match_args_len == 1:  #896 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #896 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, FTHybridLoadFields):  #896 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is FTHybridLoadFields and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, FTHybridLoadFields, 'FTHybridLoadFields', 1)  #896 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #896 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_65[0]  #896 (line in Coconut source)
                        if not _coconut_match_kwargs:  #896 (line in Coconut source)
                            _coconut_match_check_13 = True  #896 (line in Coconut source)
            if _coconut_match_check_13:  #896 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #896 (line in Coconut source)

                return ["LOAD", len(fields), *fields]  #896 (line in Coconut source)



        if _coconut_match_check_13 is False:  #893 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hybridLoadToArgs', _coconut_match_args, _coconut_match_kwargs)  #893 (line in Coconut source)




def _ftHybridOptsToArgs(opts: FTHybridOpts) -> T.List[T.Any]:  #899 (line in Coconut source)
    return [  #900 (line in Coconut source)
        *maybe([], _hybridCombineToArgs, opts.ftHybridCombine),  #901 (line in Coconut source)
        *pair(opts.ftHybridLimit, "LIMIT"),  #902 (line in Coconut source)
        *maybe([], _hybridSortToArgs, opts.ftHybridSorting),  #903 (line in Coconut source)
        *counted("PARAMS", [*flatten(opts.ftHybridParams),]),  #904 (line in Coconut source)
        *option(opts.ftHybridTimeout, "TIMEOUT"),  #905 (line in Coconut source)
        *option(opts.ftHybridFormat, "FORMAT"),  #906 (line in Coconut source)
        *maybe([], _hybridLoadToArgs, opts.ftHybridLoad),  #907 (line in Coconut source)
        *flatten(map(_groupByToArgs, opts.ftHybridGroupBy)),  #908 (line in Coconut source)
        *flatten(map(_applyToArgs, opts.ftHybridApply)),  #909 (line in Coconut source)
        *option(opts.ftHybridFilter, "FILTER"),  #910 (line in Coconut source)
        *option(opts.ftHybridDialect, "DIALECT")]  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftHybridOptsToArgs)  #899 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def _ftProfileOptsToArgs(opts: FTProfileOpts) -> T.List[T.Any]:  #915 (line in Coconut source)
    return _coconut_tail_call_of(flag)(opts.ftProfileLimited, "LIMITED")  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftProfileOptsToArgs)  #915 (line in Coconut source)


if TYPE_CHECKING:  #919 (line in Coconut source)
    def _spellcheckTermsModeToArgs(termsMode: FTSpellcheckTermsMode) -> T.List[T.Any]:  #919 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_14() -> None:  #919 (line in Coconut source)
            if _coconut.isinstance(termsMode, FTSpellcheckInclude) or _coconut.isinstance(termsMode, FTSpellcheckExclude):  #919 (line in Coconut source)
                pass  #919 (line in Coconut source)
            else:  #919 (line in Coconut source)
                _coconut.match_must_be_total(termsMode)  #919 (line in Coconut source)
        if _coconut.isinstance(termsMode, FTSpellcheckInclude):  #921 (line in Coconut source)
            _coconut_case_dictionary_0 = termsMode.dictionary  #922 (line in Coconut source)
            _coconut_case_terms_0 = termsMode.terms  #922 (line in Coconut source)
            return ["TERMS", "INCLUDE", _coconut_case_dictionary_0, *_coconut_case_terms_0]  #922 (line in Coconut source)
        if _coconut.isinstance(termsMode, FTSpellcheckExclude):  #924 (line in Coconut source)
            _coconut_case_dictionary_1 = termsMode.dictionary  #925 (line in Coconut source)
            _coconut_case_terms_1 = termsMode.terms  #925 (line in Coconut source)
            return ["TERMS", "EXCLUDE", _coconut_case_dictionary_1, *_coconut_case_terms_1]  #925 (line in Coconut source)


        raise _coconut.NotImplementedError  #919 (line in Coconut source)
else:  #919 (line in Coconut source)
    @_coconut_match_params('1 termsMode', {"termsMode": 'FTSpellcheckTermsMode', "return": 'T.List[T.Any]'})  #919 (line in Coconut source)
    def _spellcheckTermsModeToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #919 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #919 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #919 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #919 (line in Coconut source)
        if not _coconut_match_check_14:  #921 (line in Coconut source)
            if _coconut_match_args_len == 1:  #921 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #921 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, FTSpellcheckInclude):  #921 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is FTSpellcheckInclude and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, FTSpellcheckInclude, 'FTSpellcheckInclude', 2)  #921 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #921 (line in Coconut source)
                        _coconut_match_set_name_dictionary = _coconut_match_temp_67[0]  #921 (line in Coconut source)
                        _coconut_match_set_name_terms = _coconut_match_temp_67[1]  #921 (line in Coconut source)
                        if not _coconut_match_kwargs:  #921 (line in Coconut source)
                            _coconut_match_check_14 = True  #921 (line in Coconut source)
            if _coconut_match_check_14:  #921 (line in Coconut source)
                dictionary = _coconut_match_set_name_dictionary  #921 (line in Coconut source)
                terms = _coconut_match_set_name_terms  #921 (line in Coconut source)

                return ["TERMS", "INCLUDE", dictionary, *terms]  #922 (line in Coconut source)

        if not _coconut_match_check_14:  #924 (line in Coconut source)
            if _coconut_match_args_len == 1:  #924 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #924 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, FTSpellcheckExclude):  #924 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is FTSpellcheckExclude and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, FTSpellcheckExclude, 'FTSpellcheckExclude', 2)  #924 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #924 (line in Coconut source)
                        _coconut_match_set_name_dictionary = _coconut_match_temp_69[0]  #924 (line in Coconut source)
                        _coconut_match_set_name_terms = _coconut_match_temp_69[1]  #924 (line in Coconut source)
                        if not _coconut_match_kwargs:  #924 (line in Coconut source)
                            _coconut_match_check_14 = True  #924 (line in Coconut source)
            if _coconut_match_check_14:  #924 (line in Coconut source)
                dictionary = _coconut_match_set_name_dictionary  #924 (line in Coconut source)
                terms = _coconut_match_set_name_terms  #924 (line in Coconut source)

                return ["TERMS", "EXCLUDE", dictionary, *terms]  #925 (line in Coconut source)



        if _coconut_match_check_14 is False:  #919 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _spellcheckTermsModeToArgs', _coconut_match_args, _coconut_match_kwargs)  #919 (line in Coconut source)




def _ftSpellcheckOptsToArgs(opts: FTSpellcheckOpts) -> T.List[T.Any]:  #929 (line in Coconut source)
    return [  #930 (line in Coconut source)
        *option(opts.ftSpellcheckDistance, "DISTANCE"),  #931 (line in Coconut source)
        *maybe([], _spellcheckTermsModeToArgs, opts.ftSpellcheckTermsMode),  #932 (line in Coconut source)
        *option(opts.ftSpellcheckDialect, "DIALECT")]  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftSpellcheckOptsToArgs)  #929 (line in Coconut source)


if TYPE_CHECKING:  #937 (line in Coconut source)
    def _ftSugAddOptsToArgs(x: FTSugAddOpts) -> T.List[T.Any]:  #937 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_15() -> None:  #937 (line in Coconut source)
            if _coconut.isinstance(x, FTSugAddDefault) or _coconut.isinstance(x, FTSugAddWithPayload) or _coconut.isinstance(x, FTSugAddIncrement) or _coconut.isinstance(x, FTSugAddIncrementWithPayload):  #937 (line in Coconut source)
                pass  #937 (line in Coconut source)
            else:  #937 (line in Coconut source)
                _coconut.match_must_be_total(x)  #937 (line in Coconut source)
        if _coconut.isinstance(x, FTSugAddDefault):  #939 (line in Coconut source)
            return []  #939 (line in Coconut source)
        if _coconut.isinstance(x, FTSugAddWithPayload):  #940 (line in Coconut source)
            _coconut_case_payload_0 = x.x  #940 (line in Coconut source)
            return ["PAYLOAD", _coconut_case_payload_0]  #940 (line in Coconut source)
        if _coconut.isinstance(x, FTSugAddIncrement):  #941 (line in Coconut source)
            return ["INCR",]  #941 (line in Coconut source)
        if _coconut.isinstance(x, FTSugAddIncrementWithPayload):  #942 (line in Coconut source)
            _coconut_case_payload_1 = x.x  #942 (line in Coconut source)
            return ["INCR", "PAYLOAD", _coconut_case_payload_1]  #942 (line in Coconut source)


        raise _coconut.NotImplementedError  #937 (line in Coconut source)
else:  #937 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'FTSugAddOpts', "return": 'T.List[T.Any]'})  #937 (line in Coconut source)
    def _ftSugAddOptsToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #937 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #937 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #937 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #937 (line in Coconut source)
        if not _coconut_match_check_15:  #939 (line in Coconut source)
            if _coconut_match_args_len == 1:  #939 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #939 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, FTSugAddDefault):  #939 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is FTSugAddDefault and _coconut.len(_coconut_match_temp_70) == 0 else _coconut_match_data_fields(_coconut_match_temp_70, FTSugAddDefault, 'FTSugAddDefault', 0)  #939 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #939 (line in Coconut source)
                        if not _coconut_match_kwargs:  #939 (line in Coconut source)
                            _coconut_match_check_15 = True  #939 (line in Coconut source)
            if _coconut_match_check_15:  #939 (line in Coconut source)

                return []  #939 (line in Coconut source)

        if not _coconut_match_check_15:  #940 (line in Coconut source)
            if _coconut_match_args_len == 1:  #940 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #940 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, FTSugAddWithPayload):  #940 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is FTSugAddWithPayload and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, FTSugAddWithPayload, 'FTSugAddWithPayload', 1)  #940 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #940 (line in Coconut source)
                        _coconut_match_set_name_payload = _coconut_match_temp_73[0]  #940 (line in Coconut source)
                        if not _coconut_match_kwargs:  #940 (line in Coconut source)
                            _coconut_match_check_15 = True  #940 (line in Coconut source)
            if _coconut_match_check_15:  #940 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #940 (line in Coconut source)

                return ["PAYLOAD", payload]  #940 (line in Coconut source)

        if not _coconut_match_check_15:  #941 (line in Coconut source)
            if _coconut_match_args_len == 1:  #941 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #941 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, FTSugAddIncrement):  #941 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is FTSugAddIncrement and _coconut.len(_coconut_match_temp_74) == 0 else _coconut_match_data_fields(_coconut_match_temp_74, FTSugAddIncrement, 'FTSugAddIncrement', 0)  #941 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #941 (line in Coconut source)
                        if not _coconut_match_kwargs:  #941 (line in Coconut source)
                            _coconut_match_check_15 = True  #941 (line in Coconut source)
            if _coconut_match_check_15:  #941 (line in Coconut source)

                return ["INCR",]  #941 (line in Coconut source)

        if not _coconut_match_check_15:  #942 (line in Coconut source)
            if _coconut_match_args_len == 1:  #942 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #942 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, FTSugAddIncrementWithPayload):  #942 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is FTSugAddIncrementWithPayload and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, FTSugAddIncrementWithPayload, 'FTSugAddIncrementWithPayload', 1)  #942 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #942 (line in Coconut source)
                        _coconut_match_set_name_payload = _coconut_match_temp_77[0]  #942 (line in Coconut source)
                        if not _coconut_match_kwargs:  #942 (line in Coconut source)
                            _coconut_match_check_15 = True  #942 (line in Coconut source)
            if _coconut_match_check_15:  #942 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #942 (line in Coconut source)

                return ["INCR", "PAYLOAD", payload]  #942 (line in Coconut source)



        if _coconut_match_check_15 is False:  #937 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ftSugAddOptsToArgs', _coconut_match_args, _coconut_match_kwargs)  #937 (line in Coconut source)




@_coconut_tco  #945 (line in Coconut source)
def _ftCursorReadOptsToArgs(opts: FTCursorReadOpts) -> T.List[T.Any]:  #945 (line in Coconut source)
    return _coconut_tail_call_of(option)(opts.ftCursorReadCount, "COUNT")  #946 (line in Coconut source)


#: ftList :: RedisCtx m f => m (f [ByteString])
#:  -- returns a list of all existing indexes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ftCursorReadOptsToArgs)  #945 (line in Coconut source)


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #951 (line in Coconut source)
ftList: Returning[_coconut.typing.Sequence[bytes]] = sendRequest(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["FT._LIST",])  #951 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #951 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def ftAggregateOpts(  #954 (line in Coconut source)
    index: ByteString,  #955 (line in Coconut source)
    query: ByteString,  #956 (line in Coconut source)
    opts: FTAggregateOpts  #957 (line in Coconut source)
    ) -> Returning[Reply]:  #958 (line in Coconut source)
    """
    ftAggregateOpts :: RedisCtx m f => ByteString -> ByteString -> FTAggregateOpts -> m (f Reply)
    -- run a search query on an index and perform aggregate transformations on the
    --  results
    """  #963 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["FT.AGGREGATE", index, query, *_ftAggregateOptsToArgs(opts)])  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAggregateOpts)  #954 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def ftAggregate(index: ByteString, query: ByteString) -> Returning[Reply]:  #967 (line in Coconut source)
    """
    ftAggregate :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- run a search query on an index and perform aggregate transformations on the
    --  results
    """  #972 (line in Coconut source)
    return _coconut_tail_call_of(ftAggregateOpts)(index, query, defaultFTAggregateOpts)  #973 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAggregate)  #967 (line in Coconut source)


@_coconut_tco  #976 (line in Coconut source)
def ftAliasAdd(alias: ByteString, index: ByteString) -> Returning[Status]:  #976 (line in Coconut source)
    """
    ftAliasAdd :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- adds an alias to the index
    """  #980 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.ALIASADD", alias, index])  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAliasAdd)  #976 (line in Coconut source)


@_coconut_tco  #984 (line in Coconut source)
def ftAliasDel(alias: ByteString) -> Returning[Status]:  #984 (line in Coconut source)
    """
    ftAliasDel :: RedisCtx m f => ByteString -> m (f Status)
    -- deletes an alias from the index
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.ALIASDEL", alias])  #989 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAliasDel)  #984 (line in Coconut source)


@_coconut_tco  #992 (line in Coconut source)
def ftAliasUpdate(alias: ByteString, index: ByteString) -> Returning[Status]:  #992 (line in Coconut source)
    """
    ftAliasUpdate :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- adds or updates an alias to the index
    """  #996 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.ALIASUPDATE", alias, index])  #997 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAliasUpdate)  #992 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def ftAlterOpts(  #1000 (line in Coconut source)
    index: ByteString,  #1001 (line in Coconut source)
    field: FTCreateField,  #1002 (line in Coconut source)
    opts: FTAlterOpts  #1003 (line in Coconut source)
    ) -> Returning[Status]:  #1004 (line in Coconut source)
    """
    ftAlterOpts :: RedisCtx m f => ByteString -> FTCreateField -> FTAlterOpts -> m (f Status)
    -- adds a new field to the index
    """  #1008 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #1009 (line in Coconut source)
        Status, [  #1010 (line in Coconut source)
            "FT.ALTER",  #1012 (line in Coconut source)
            index,  #1013 (line in Coconut source)
            *_ftAlterOptsToArgs(opts),  #1014 (line in Coconut source)
            "SCHEMA",  #1015 (line in Coconut source)
            "ADD",  #1016 (line in Coconut source)
            *_createFieldToArgs(field)])  #1017 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAlterOpts)  #1000 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def ftAlter(index: ByteString, field: FTCreateField) -> Returning[Status]:  #1022 (line in Coconut source)
    """
    ftAlter :: RedisCtx m f => ByteString -> FTCreateField -> m (f Status)
    -- adds a new field to the index
    """  #1026 (line in Coconut source)
    return _coconut_tail_call_of(ftAlterOpts)(index, field, defaultFTAlterOpts)  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftAlter)  #1022 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def ftConfigSet(setting: ByteString, value: ByteString) -> Returning[Status]:  #1030 (line in Coconut source)
    """
    ftConfigSet :: RedisCtx m f => ByteString -> ByteString -> m (f Status)
    -- sets runtime configuration options
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.CONFIG", "SET", setting, value])  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftConfigSet)  #1030 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def ftConfigGet(setting: ByteString) -> Returning[Reply]:  #1038 (line in Coconut source)
    """
    ftConfigGet :: RedisCtx m f => ByteString -> m (f Reply)
    -- retrieves runtime configuration options
    """  #1042 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["FT.CONFIG", "GET", setting])  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftConfigGet)  #1038 (line in Coconut source)


@_coconut_tco  #1046 (line in Coconut source)
def ftCreateOpts(  #1046 (line in Coconut source)
    index: ByteString,  #1047 (line in Coconut source)
    fields: _coconut.typing.Sequence[FTCreateField],  #1048 (line in Coconut source)
    opts: FTCreateOpts  #1049 (line in Coconut source)
    ) -> Returning[Status]:  #1050 (line in Coconut source)
    """
    ftCreateOpts :: RedisCtx m f => ByteString -> NonEmpty FTCreateField -> FTCreateOpts -> m (f Status)
    -- creates an index with the given spec
    """  #1054 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #1055 (line in Coconut source)
        Status, [  #1056 (line in Coconut source)
            "FT.CREATE",  #1058 (line in Coconut source)
            index,  #1059 (line in Coconut source)
            *_ftCreateOptsToArgs(opts),  #1060 (line in Coconut source)
            "SCHEMA",  #1061 (line in Coconut source)
            *flatten(map(_createFieldToArgs, fields))])  #1062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftCreateOpts)  #1046 (line in Coconut source)


@_coconut_tco  #1067 (line in Coconut source)
def ftCreate(index: ByteString, fields: _coconut.typing.Sequence[FTCreateField]) -> Returning[Status]:  #1067 (line in Coconut source)
    """
    ftCreate :: RedisCtx m f => ByteString -> NonEmpty FTCreateField -> m (f Status)
    -- creates an index with the given spec
    """  #1071 (line in Coconut source)
    return _coconut_tail_call_of(ftCreateOpts)(index, fields, defaultFTCreateOpts)  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftCreate)  #1067 (line in Coconut source)


@_coconut_tco  #1075 (line in Coconut source)
def ftCursorDel(index: ByteString, cursorId: int) -> Returning[Status]:  #1075 (line in Coconut source)
    """
    ftCursorDel :: RedisCtx m f => ByteString -> Integer -> m (f Status)
    -- deletes a cursor
    """  #1079 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.CURSOR", "DEL", index, cursorId])  #1080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftCursorDel)  #1075 (line in Coconut source)


@_coconut_tco  #1083 (line in Coconut source)
def ftCursorReadOpts(  #1083 (line in Coconut source)
    index: ByteString,  #1084 (line in Coconut source)
    cursorId: int,  #1085 (line in Coconut source)
    opts: FTCursorReadOpts  #1086 (line in Coconut source)
    ) -> Returning[Reply]:  #1087 (line in Coconut source)
    """
    ftCursorReadOpts :: RedisCtx m f => ByteString -> Integer -> FTCursorReadOpts -> m (f Reply)
    -- reads from a cursor
    """  #1091 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #1092 (line in Coconut source)
        Reply, ["FT.CURSOR", "READ", index, cursorId, *_ftCursorReadOptsToArgs(opts)])  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftCursorReadOpts)  #1083 (line in Coconut source)


@_coconut_tco  #1097 (line in Coconut source)
def ftCursorRead(index: ByteString, cursorId: int) -> Returning[Reply]:  #1097 (line in Coconut source)
    """
    ftCursorRead :: RedisCtx m f => ByteString -> Integer -> m (f Reply)
    -- reads from a cursor
    """  #1101 (line in Coconut source)
    return _coconut_tail_call_of(ftCursorReadOpts)(index, cursorId, defaultFTCursorReadOpts)  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftCursorRead)  #1097 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def ftDictAdd(dict_: ByteString, terms: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #1105 (line in Coconut source)
    """
    ftDictAdd :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- adds terms to a dictionary
    """  #1109 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["FT.DICTADD", dict_, *terms])  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftDictAdd)  #1105 (line in Coconut source)


@_coconut_tco  #1113 (line in Coconut source)
def ftDictDel(dict_: ByteString, terms: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #1113 (line in Coconut source)
    """
    ftDictDel :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- deletes terms from a dictionary
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["FT.DICTDEL", dict_, *terms])  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftDictDel)  #1113 (line in Coconut source)


@_coconut_tco  #1121 (line in Coconut source)
def ftDropIndex(index: ByteString) -> Returning[Status]:  #1121 (line in Coconut source)
    """
    ftDropIndex :: RedisCtx m f => ByteString -> m (f Status)
    -- deletes the index
    """  #1125 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.DROPINDEX", index])  #1126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftDropIndex)  #1121 (line in Coconut source)


@_coconut_tco  #1129 (line in Coconut source)
def ftDropIndexDeleteDocs(index: ByteString) -> Returning[Status]:  #1129 (line in Coconut source)
    """
    ftDropIndexDeleteDocs :: RedisCtx m f => ByteString -> m (f Status)
    -- deletes the index
    """  #1133 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FT.DROPINDEX", index, "DD"])  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftDropIndexDeleteDocs)  #1129 (line in Coconut source)


@_coconut_tco  #1137 (line in Coconut source)
def ftExplainOpts(  #1137 (line in Coconut source)
    index: ByteString,  #1138 (line in Coconut source)
    query: ByteString,  #1139 (line in Coconut source)
    opts: FTExplainOpts  #1140 (line in Coconut source)
    ) -> Returning[bytes]:  #1141 (line in Coconut source)
    """
    ftExplainOpts :: RedisCtx m f => ByteString -> ByteString -> FTExplainOpts -> m (f ByteString)
    -- returns the execution plan for a complex query
    """  #1145 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["FT.EXPLAIN", index, query, *_ftExplainOptsToArgs(opts)])  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftExplainOpts)  #1137 (line in Coconut source)


@_coconut_tco  #1149 (line in Coconut source)
def ftExplain(index: ByteString, query: ByteString) -> Returning[bytes]:  #1149 (line in Coconut source)
    """
    ftExplain :: RedisCtx m f => ByteString -> ByteString -> m (f ByteString)
    -- returns the execution plan for a complex query
    """  #1153 (line in Coconut source)
    return _coconut_tail_call_of(ftExplainOpts)(index, query, defaultFTExplainOpts)  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftExplain)  #1149 (line in Coconut source)


@_coconut_tco  #1157 (line in Coconut source)
def ftHybridOpts(  #1157 (line in Coconut source)
    index: ByteString,  #1158 (line in Coconut source)
    searchClause: FTHybridSearchClause,  #1159 (line in Coconut source)
    vsimClause: FTHybridVSimClause,  #1160 (line in Coconut source)
    opts: FTHybridOpts  #1161 (line in Coconut source)
    ) -> Returning[Reply]:  #1162 (line in Coconut source)
    """
    ftHybridOpts :: RedisCtx m f => ByteString -> FTHybridSearchClause -> FTHybridVSimClause ->
        FTHybridOpts -> m (f Reply)
    -- performs hybrid search combining text search and vector similarity with
    --  configurable fusion methods
    """  #1168 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #1169 (line in Coconut source)
        Reply, [  #1170 (line in Coconut source)
            "FT.HYBRID",  #1172 (line in Coconut source)
            index,  #1173 (line in Coconut source)
            *_hybridSearchClauseToArgs(searchClause),  #1174 (line in Coconut source)
            *_hybridVSimClauseToArgs(vsimClause),  #1175 (line in Coconut source)
            *_ftHybridOptsToArgs(opts)])  #1176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftHybridOpts)  #1157 (line in Coconut source)


@_coconut_tco  #1181 (line in Coconut source)
def ftHybrid(  #1181 (line in Coconut source)
    index: ByteString,  #1182 (line in Coconut source)
    searchClause: FTHybridSearchClause,  #1183 (line in Coconut source)
    vsimClause: FTHybridVSimClause  #1184 (line in Coconut source)
    ) -> Returning[Reply]:  #1185 (line in Coconut source)
    """
    ftHybrid :: RedisCtx m f => ByteString -> FTHybridSearchClause -> FTHybridVSimClause -> m (f Reply)
    -- performs hybrid search combining text search and vector similarity with
    --  configurable fusion methods
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(ftHybridOpts)(index, searchClause, vsimClause, defaultFTHybridOpts)  #1191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftHybrid)  #1181 (line in Coconut source)


@_coconut_tco  #1194 (line in Coconut source)
def ftInfo(index: ByteString) -> Returning[Reply]:  #1194 (line in Coconut source)
    """
    ftInfo :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns information and statistics on the index
    """  #1198 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["FT.INFO", index])  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftInfo)  #1194 (line in Coconut source)


@_coconut_tco  #1202 (line in Coconut source)
def ftProfileOpts(  #1202 (line in Coconut source)
    index: ByteString,  #1203 (line in Coconut source)
    queryType: FTProfileQueryType,  #1204 (line in Coconut source)
    query: ByteString,  #1205 (line in Coconut source)
    opts: FTProfileOpts  #1206 (line in Coconut source)
    ) -> Returning[Reply]:  #1207 (line in Coconut source)
    """
    ftProfileOpts :: RedisCtx m f => ByteString -> FTProfileQueryType -> ByteString ->
        FTProfileOpts -> m (f Reply)
    -- performs a `FT.SEARCH` or `FT.AGGREGATE` command and collects performance
    --  information
    """  #1213 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #1214 (line in Coconut source)
        Reply,  #1215 (line in Coconut source)
        ["FT.PROFILE", index, queryType, *_ftProfileOptsToArgs(opts), "QUERY", query])  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftProfileOpts)  #1202 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def ftProfile(  #1220 (line in Coconut source)
    index: ByteString,  #1221 (line in Coconut source)
    queryType: FTProfileQueryType,  #1222 (line in Coconut source)
    query: ByteString  #1223 (line in Coconut source)
    ) -> Returning[Reply]:  #1224 (line in Coconut source)
    """
    ftProfile :: RedisCtx m f => ByteString -> FTProfileQueryType -> ByteString -> m (f Reply)
    -- performs a `FT.SEARCH` or `FT.AGGREGATE` command and collects performance
    --  information
    """  #1229 (line in Coconut source)
    return _coconut_tail_call_of(ftProfileOpts)(index, queryType, query, defaultFTProfileOpts)  #1230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftProfile)  #1220 (line in Coconut source)


@_coconut_tco  #1233 (line in Coconut source)
def ftSearchOpts(  #1233 (line in Coconut source)
    index: ByteString,  #1234 (line in Coconut source)
    query: ByteString,  #1235 (line in Coconut source)
    opts: FTSearchOpts  #1236 (line in Coconut source)
    ) -> Returning[Reply]:  #1237 (line in Coconut source)
    """
    ftSearchOpts :: RedisCtx m f => ByteString -> ByteString -> FTSearchOpts -> m (f Reply)
    -- searches the index with a textual query, returning either documents or just
    --  ids
    """  #1242 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["FT.SEARCH", index, query, *_ftSearchOptsToArgs(opts)])  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSearchOpts)  #1233 (line in Coconut source)


@_coconut_tco  #1246 (line in Coconut source)
def ftSearch(index: ByteString, query: ByteString) -> Returning[Reply]:  #1246 (line in Coconut source)
    """
    ftSearch :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- searches the index with a textual query, returning either documents or just
    --  ids
    """  #1251 (line in Coconut source)
    return _coconut_tail_call_of(ftSearchOpts)(index, query, defaultFTSearchOpts)  #1252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSearch)  #1246 (line in Coconut source)


@_coconut_tco  #1255 (line in Coconut source)
def ftSpellcheckOpts(  #1255 (line in Coconut source)
    index: ByteString,  #1256 (line in Coconut source)
    query: ByteString,  #1257 (line in Coconut source)
    opts: FTSpellcheckOpts  #1258 (line in Coconut source)
    ) -> Returning[Reply]:  #1259 (line in Coconut source)
    """
    ftSpellcheckOpts :: RedisCtx m f => ByteString -> ByteString -> FTSpellcheckOpts -> m (f Reply)
    -- performs spelling correction on a query, returning suggestions for
    --  misspelled terms
    """  #1264 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["FT.SPELLCHECK", index, query, *_ftSpellcheckOptsToArgs(opts)])  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSpellcheckOpts)  #1255 (line in Coconut source)


@_coconut_tco  #1268 (line in Coconut source)
def ftSpellcheck(index: ByteString, query: ByteString) -> Returning[Reply]:  #1268 (line in Coconut source)
    """
    ftSpellcheck :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- performs spelling correction on a query, returning suggestions for
    --  misspelled terms
    """  #1273 (line in Coconut source)
    return _coconut_tail_call_of(ftSpellcheckOpts)(index, query, defaultFTSpellcheckOpts)  #1274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSpellcheck)  #1268 (line in Coconut source)


@_coconut_tco  #1277 (line in Coconut source)
def ftSugAddOpts(  #1277 (line in Coconut source)
    key: ByteString,  #1278 (line in Coconut source)
    string: ByteString,  #1279 (line in Coconut source)
    score: float,  #1280 (line in Coconut source)
    opts: FTSugAddOpts  #1281 (line in Coconut source)
    ) -> Returning[int]:  #1282 (line in Coconut source)
    """
    ftSugAddOpts :: RedisCtx m f => ByteString -> ByteString -> Double -> FTSugAddOpts -> m (f Integer)
    -- adds a suggestion string to an auto-complete suggestion dictionary
    """  #1286 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["FT.SUGADD", key, string, score, *_ftSugAddOptsToArgs(opts)])  #1287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSugAddOpts)  #1277 (line in Coconut source)


@_coconut_tco  #1290 (line in Coconut source)
def ftSugAdd(key: ByteString, string: ByteString, score: float) -> Returning[int]:  #1290 (line in Coconut source)
    """
    ftSugAdd :: RedisCtx m f => ByteString -> ByteString -> Double -> m (f Integer)
    -- adds a suggestion string to an auto-complete suggestion dictionary
    """  #1294 (line in Coconut source)
    return _coconut_tail_call_of(ftSugAddOpts)(key, string, score, FTSugAddDefault())  #1295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSugAdd)  #1290 (line in Coconut source)


@_coconut_tco  #1298 (line in Coconut source)
def ftSugDel(key: ByteString, string: ByteString) -> Returning[int]:  #1298 (line in Coconut source)
    """
    ftSugDel :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- deletes a string from a suggestion index
    """  #1302 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["FT.SUGDEL", key, string])  #1303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSugDel)  #1298 (line in Coconut source)


@_coconut_tco  #1306 (line in Coconut source)
def ftSugLen(key: ByteString) -> Returning[int]:  #1306 (line in Coconut source)
    """
    ftSugLen :: RedisCtx m f => ByteString -> m (f Integer)
    -- gets the size of an auto-complete suggestion dictionary
    """  #1310 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["FT.SUGLEN", key])  #1311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftSugLen)  #1306 (line in Coconut source)


@_coconut_tco  #1314 (line in Coconut source)
def ftTagVals(index: ByteString, field: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #1314 (line in Coconut source)
    """
    ftTagVals :: RedisCtx m f => ByteString -> ByteString -> m (f [ByteString])
    -- returns the distinct tags indexed in a Tag field
    """  #1318 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #1319 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_1], ["FT.TAGVALS", index, field])  #1319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ftTagVals)  #1314 (line in Coconut source)


__all__ = [  #1322 (line in Coconut source)
    "FTOn",  #1323 (line in Coconut source)
    "FTOnHash",  #1324 (line in Coconut source)
    "FTOnJson",  #1325 (line in Coconut source)
    "FTIndexAllMode",  #1326 (line in Coconut source)
    "FTIndexAllEnable",  #1327 (line in Coconut source)
    "FTIndexAllDisable",  #1328 (line in Coconut source)
    "FTFieldIdentifier",  #1329 (line in Coconut source)
    "FTFieldName",  #1330 (line in Coconut source)
    "FTFieldNameAs",  #1331 (line in Coconut source)
    "FTSortable",  #1332 (line in Coconut source)
    "FTSortableNormalized",  #1333 (line in Coconut source)
    "FTSortableUnf",  #1334 (line in Coconut source)
    "FTCommonFieldOpts",  #1335 (line in Coconut source)
    "defaultFTCommonFieldOpts",  #1336 (line in Coconut source)
    "FTTextFieldOpts",  #1337 (line in Coconut source)
    "defaultFTTextFieldOpts",  #1338 (line in Coconut source)
    "FTTagFieldOpts",  #1339 (line in Coconut source)
    "defaultFTTagFieldOpts",  #1340 (line in Coconut source)
    "FTGeoShapeFieldOpts",  #1341 (line in Coconut source)
    "defaultFTGeoShapeFieldOpts",  #1342 (line in Coconut source)
    "FTVectorFieldOpts",  #1343 (line in Coconut source)
    "FTCreateField",  #1344 (line in Coconut source)
    "FTCreateTextField",  #1345 (line in Coconut source)
    "FTCreateTagField",  #1346 (line in Coconut source)
    "FTCreateNumericField",  #1347 (line in Coconut source)
    "FTCreateGeoField",  #1348 (line in Coconut source)
    "FTCreateGeoShapeField",  #1349 (line in Coconut source)
    "FTCreateVectorField",  #1350 (line in Coconut source)
    "FTCreateOpts",  #1351 (line in Coconut source)
    "defaultFTCreateOpts",  #1352 (line in Coconut source)
    "FTAlterOpts",  #1353 (line in Coconut source)
    "defaultFTAlterOpts",  #1354 (line in Coconut source)
    "FTExplainOpts",  #1355 (line in Coconut source)
    "defaultFTExplainOpts",  #1356 (line in Coconut source)
    "FTSearchContentMode",  #1357 (line in Coconut source)
    "FTSearchReturnDocuments",  #1358 (line in Coconut source)
    "FTSearchReturnIdsOnly",  #1359 (line in Coconut source)
    "FTSearchScoreMode",  #1360 (line in Coconut source)
    "FTSearchNoScores",  #1361 (line in Coconut source)
    "FTSearchWithScores",  #1362 (line in Coconut source)
    "FTSearchWithExplainScore",  #1363 (line in Coconut source)
    "FTSearchPayloadMode",  #1364 (line in Coconut source)
    "FTSearchNoPayloads",  #1365 (line in Coconut source)
    "FTSearchWithPayloads",  #1366 (line in Coconut source)
    "FTSearchSortKeysMode",  #1367 (line in Coconut source)
    "FTSearchNoSortKeys",  #1368 (line in Coconut source)
    "FTSearchWithSortKeys",  #1369 (line in Coconut source)
    "FTReturnField",  #1370 (line in Coconut source)
    "FTReturnFieldNamed",  #1371 (line in Coconut source)
    "FTReturnFieldAs",  #1372 (line in Coconut source)
    "FTSummarizeOpts",  #1373 (line in Coconut source)
    "defaultFTSummarizeOpts",  #1374 (line in Coconut source)
    "FTHighlightOpts",  #1375 (line in Coconut source)
    "defaultFTHighlightOpts",  #1376 (line in Coconut source)
    "FTNumericFilter",  #1377 (line in Coconut source)
    "FTGeoFilter",  #1378 (line in Coconut source)
    "FTSortBy",  #1379 (line in Coconut source)
    "FTSearchOpts",  #1380 (line in Coconut source)
    "defaultFTSearchOpts",  #1381 (line in Coconut source)
    "FTAggregateLoad",  #1382 (line in Coconut source)
    "FTAggregateLoadAll",  #1383 (line in Coconut source)
    "FTAggregateLoadFields",  #1384 (line in Coconut source)
    "FTSortProperty",  #1385 (line in Coconut source)
    "FTReduce",  #1386 (line in Coconut source)
    "FTGroupBy",  #1387 (line in Coconut source)
    "FTApply",  #1388 (line in Coconut source)
    "FTCursorOpts",  #1389 (line in Coconut source)
    "defaultFTCursorOpts",  #1390 (line in Coconut source)
    "FTAggregateOpts",  #1391 (line in Coconut source)
    "defaultFTAggregateOpts",  #1392 (line in Coconut source)
    "FTHybridSearchClause",  #1393 (line in Coconut source)
    "FTHybridVectorQuery",  #1394 (line in Coconut source)
    "FTHybridKnn",  #1395 (line in Coconut source)
    "FTHybridRange",  #1396 (line in Coconut source)
    "FTHybridVSimClause",  #1397 (line in Coconut source)
    "FTHybridCombine",  #1398 (line in Coconut source)
    "FTHybridCombineRRF",  #1399 (line in Coconut source)
    "FTHybridCombineLinear",  #1400 (line in Coconut source)
    "FTHybridSort",  #1401 (line in Coconut source)
    "FTHybridSortBy",  #1402 (line in Coconut source)
    "FTHybridNoSort",  #1403 (line in Coconut source)
    "FTHybridLoad",  #1404 (line in Coconut source)
    "FTHybridLoadFields",  #1405 (line in Coconut source)
    "FTHybridLoadAll",  #1406 (line in Coconut source)
    "FTHybridOpts",  #1407 (line in Coconut source)
    "defaultFTHybridOpts",  #1408 (line in Coconut source)
    "FTProfileQueryType",  #1409 (line in Coconut source)
    "FTProfileSearch",  #1410 (line in Coconut source)
    "FTProfileHybrid",  #1411 (line in Coconut source)
    "FTProfileAggregate",  #1412 (line in Coconut source)
    "FTProfileOpts",  #1413 (line in Coconut source)
    "defaultFTProfileOpts",  #1414 (line in Coconut source)
    "FTSpellcheckTermsMode",  #1415 (line in Coconut source)
    "FTSpellcheckInclude",  #1416 (line in Coconut source)
    "FTSpellcheckExclude",  #1417 (line in Coconut source)
    "FTSpellcheckOpts",  #1418 (line in Coconut source)
    "defaultFTSpellcheckOpts",  #1419 (line in Coconut source)
    "FTSugAddOpts",  #1420 (line in Coconut source)
    "FTSugAddDefault",  #1421 (line in Coconut source)
    "FTSugAddWithPayload",  #1422 (line in Coconut source)
    "FTSugAddIncrement",  #1423 (line in Coconut source)
    "FTSugAddIncrementWithPayload",  #1424 (line in Coconut source)
    "FTCursorReadOpts",  #1425 (line in Coconut source)
    "defaultFTCursorReadOpts",  #1426 (line in Coconut source)
    "ftList",  #1427 (line in Coconut source)
    "ftAggregateOpts",  #1428 (line in Coconut source)
    "ftAggregate",  #1429 (line in Coconut source)
    "ftAliasAdd",  #1430 (line in Coconut source)
    "ftAliasDel",  #1431 (line in Coconut source)
    "ftAliasUpdate",  #1432 (line in Coconut source)
    "ftAlterOpts",  #1433 (line in Coconut source)
    "ftAlter",  #1434 (line in Coconut source)
    "ftConfigSet",  #1435 (line in Coconut source)
    "ftConfigGet",  #1436 (line in Coconut source)
    "ftCreateOpts",  #1437 (line in Coconut source)
    "ftCreate",  #1438 (line in Coconut source)
    "ftCursorDel",  #1439 (line in Coconut source)
    "ftCursorReadOpts",  #1440 (line in Coconut source)
    "ftCursorRead",  #1441 (line in Coconut source)
    "ftDictAdd",  #1442 (line in Coconut source)
    "ftDictDel",  #1443 (line in Coconut source)
    "ftDropIndex",  #1444 (line in Coconut source)
    "ftDropIndexDeleteDocs",  #1445 (line in Coconut source)
    "ftExplainOpts",  #1446 (line in Coconut source)
    "ftExplain",  #1447 (line in Coconut source)
    "ftHybridOpts",  #1448 (line in Coconut source)
    "ftHybrid",  #1449 (line in Coconut source)
    "ftInfo",  #1450 (line in Coconut source)
    "ftProfileOpts",  #1451 (line in Coconut source)
    "ftProfile",  #1452 (line in Coconut source)
    "ftSearchOpts",  #1453 (line in Coconut source)
    "ftSearch",  #1454 (line in Coconut source)
    "ftSpellcheckOpts",  #1455 (line in Coconut source)
    "ftSpellcheck",  #1456 (line in Coconut source)
    "ftSugAddOpts",  #1457 (line in Coconut source)
    "ftSugAdd",  #1458 (line in Coconut source)
    "ftSugDel",  #1459 (line in Coconut source)
    "ftSugLen",  #1460 (line in Coconut source)
    "ftTagVals"]  #1461 (line in Coconut source)
