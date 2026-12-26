#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7b191

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/JSON.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.JSON: JSON documents.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #8 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #8 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #9 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #10 (line in Coconut source)
from prelude.Database.Redis.Types import option  #10 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #10 (line in Coconut source)


class JSONGetOpts(_coconut.NamedTuple("JSONGetOpts", [("jsonGetIndent", 'Maybe[ByteString]'), ("jsonGetNewline", 'Maybe[ByteString]'), ("jsonGetSpace", 'Maybe[ByteString]'), ("jsonGetPaths", '_coconut.typing.Sequence[ByteString]')])):  #13 (line in Coconut source)
    """
    data JSONGetOpts = JSONGetOpts {..}
    """  #21 (line in Coconut source)


    #: defaultJSONGetOpts :: JSONGetOpts
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('jsonGetIndent', 'jsonGetNewline', 'jsonGetSpace', 'jsonGetPaths')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        jsonGetIndent: Maybe[ByteString]  #13 (line in Coconut source)
        jsonGetNewline: Maybe[ByteString]  #13 (line in Coconut source)
        jsonGetSpace: Maybe[ByteString]  #13 (line in Coconut source)
        jsonGetPaths: _coconut.typing.Sequence[ByteString]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jsonGetIndent, jsonGetNewline, jsonGetSpace, jsonGetPaths,) = _coconut.data_field_getters(4)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls,  #13 (line in Coconut source)
        jsonGetIndent: Maybe[ByteString]=nothing,  #14 (line in Coconut source)
        jsonGetNewline: Maybe[ByteString]=nothing,  #15 (line in Coconut source)
        jsonGetSpace: Maybe[ByteString]=nothing,  #16 (line in Coconut source)
        jsonGetPaths: _coconut.typing.Sequence[ByteString]=[]):  #17 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (jsonGetIndent, jsonGetNewline, jsonGetSpace, jsonGetPaths))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #13 (line in Coconut source)
        _field_defaults = {"jsonGetIndent": __new__.__defaults__[0], "jsonGetNewline": __new__.__defaults__[1], "jsonGetSpace": __new__.__defaults__[2], "jsonGetPaths": __new__.__defaults__[3]}  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jsonGetIndent', 'jsonGetNewline', 'jsonGetSpace', 'jsonGetPaths'))  #13 (line in Coconut source)

defaultJSONGetOpts: JSONGetOpts = JSONGetOpts()  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


class _coconut_union_JSONSetCondition(_coconut.union_base):  #28 (line in Coconut source)
    """
    data JSONSetCondition = JSONSetIfNotExists | JSONSetIfExists
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JSONSetIfNotExists], _coconut.typing.Type[JSONSetIfExists]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONSetCondition]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('JSONSetIfNotExists', 'JSONSetIfExists')  #28 (line in Coconut source)

    if TYPE_CHECKING:  #36 (line in Coconut source)
        def __encode__(self: JSONSetCondition) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
                if _coconut.isinstance(self, JSONSetIfNotExists) or _coconut.isinstance(self, JSONSetIfExists):  #36 (line in Coconut source)
                    pass  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #36 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetIfNotExists):  #38 (line in Coconut source)
                return b"NX"  #38 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetIfExists):  #39 (line in Coconut source)
                return b"XX"  #39 (line in Coconut source)


            raise _coconut.NotImplementedError  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #36 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, JSONSetIfNotExists):  #38 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is JSONSetIfNotExists and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, JSONSetIfNotExists, 'JSONSetIfNotExists', 0)  #38 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)

                    return b"NX"  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, JSONSetIfExists):  #39 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is JSONSetIfExists and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, JSONSetIfExists, 'JSONSetIfExists', 0)  #39 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)

                    return b"XX"  #39 (line in Coconut source)



            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JSONSetCondition = _coconut.class_named(_coconut_py_str('JSONSetCondition'))(_coconut_union_JSONSetCondition)  #28 (line in Coconut source)
class JSONSetIfNotExists(_coconut_union_JSONSetCondition, _coconut.collections.namedtuple("JSONSetIfNotExists", ()), _coconut.union_variant):  #32 (line in Coconut source)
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

class JSONSetIfExists(_coconut_union_JSONSetCondition, _coconut.collections.namedtuple("JSONSetIfExists", ()), _coconut.union_variant):  #33 (line in Coconut source)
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


if TYPE_CHECKING:  #28 (line in Coconut source)
    JSONSetCondition = JSONSetIfNotExists | JSONSetIfExists  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_JSONSetCondition.__union_variants__ = (JSONSetIfNotExists, JSONSetIfExists)  #28 (line in Coconut source)
    _coconut_union_JSONSetCondition.__union__ = _coconut_union_JSONSetCondition  #28 (line in Coconut source)
    JSONSetCondition = _coconut_union_JSONSetCondition  #28 (line in Coconut source)

class _coconut_union_JSONSetFPHA(_coconut.union_base):  #42 (line in Coconut source)
    """
    data JSONSetFPHA = JSONSetFP16 | JSONSetBF16 | JSONSetFP32 | JSONSetFP64
    """  #45 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JSONSetFP16], _coconut.typing.Type[JSONSetBF16], _coconut.typing.Type[JSONSetFP32], _coconut.typing.Type[JSONSetFP64]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONSetFPHA]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('JSONSetFP16', 'JSONSetBF16', 'JSONSetFP32', 'JSONSetFP64')  #42 (line in Coconut source)

    if TYPE_CHECKING:  #52 (line in Coconut source)
        def __encode__(self: JSONSetFPHA) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #52 (line in Coconut source)
                if _coconut.isinstance(self, JSONSetFP16) or _coconut.isinstance(self, JSONSetBF16) or _coconut.isinstance(self, JSONSetFP32) or _coconut.isinstance(self, JSONSetFP64):  #52 (line in Coconut source)
                    pass  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #52 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetFP16):  #54 (line in Coconut source)
                return b"FP16"  #54 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetBF16):  #55 (line in Coconut source)
                return b"BF16"  #55 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetFP32):  #56 (line in Coconut source)
                return b"FP32"  #56 (line in Coconut source)
            if _coconut.isinstance(self, JSONSetFP64):  #57 (line in Coconut source)
                return b"FP64"  #57 (line in Coconut source)


            raise _coconut.NotImplementedError  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #52 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #52 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #52 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if not _coconut_match_check_1:  #54 (line in Coconut source)
                if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, JSONSetFP16):  #54 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is JSONSetFP16 and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, JSONSetFP16, 'JSONSetFP16', 0)  #54 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_1 = True  #54 (line in Coconut source)
                if _coconut_match_check_1:  #54 (line in Coconut source)

                    return b"FP16"  #54 (line in Coconut source)

            if not _coconut_match_check_1:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, JSONSetBF16):  #55 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is JSONSetBF16 and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, JSONSetBF16, 'JSONSetBF16', 0)  #55 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)

                    return b"BF16"  #55 (line in Coconut source)

            if not _coconut_match_check_1:  #56 (line in Coconut source)
                if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, JSONSetFP32):  #56 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is JSONSetFP32 and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, JSONSetFP32, 'JSONSetFP32', 0)  #56 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_1 = True  #56 (line in Coconut source)
                if _coconut_match_check_1:  #56 (line in Coconut source)

                    return b"FP32"  #56 (line in Coconut source)

            if not _coconut_match_check_1:  #57 (line in Coconut source)
                if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, JSONSetFP64):  #57 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is JSONSetFP64 and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, JSONSetFP64, 'JSONSetFP64', 0)  #57 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)

                    return b"FP64"  #57 (line in Coconut source)



            if _coconut_match_check_1 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JSONSetFPHA = _coconut.class_named(_coconut_py_str('JSONSetFPHA'))(_coconut_union_JSONSetFPHA)  #42 (line in Coconut source)
class JSONSetFP16(_coconut_union_JSONSetFPHA, _coconut.collections.namedtuple("JSONSetFP16", ()), _coconut.union_variant):  #46 (line in Coconut source)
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

class JSONSetBF16(_coconut_union_JSONSetFPHA, _coconut.collections.namedtuple("JSONSetBF16", ()), _coconut.union_variant):  #47 (line in Coconut source)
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

class JSONSetFP32(_coconut_union_JSONSetFPHA, _coconut.collections.namedtuple("JSONSetFP32", ()), _coconut.union_variant):  #48 (line in Coconut source)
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

class JSONSetFP64(_coconut_union_JSONSetFPHA, _coconut.collections.namedtuple("JSONSetFP64", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    JSONSetFPHA = JSONSetFP16 | JSONSetBF16 | JSONSetFP32 | JSONSetFP64  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_JSONSetFPHA.__union_variants__ = (JSONSetFP16, JSONSetBF16, JSONSetFP32, JSONSetFP64)  #42 (line in Coconut source)
    _coconut_union_JSONSetFPHA.__union__ = _coconut_union_JSONSetFPHA  #42 (line in Coconut source)
    JSONSetFPHA = _coconut_union_JSONSetFPHA  #42 (line in Coconut source)

class JSONSetOpts(_coconut.NamedTuple("JSONSetOpts", [("jsonSetCondition", 'Maybe[JSONSetCondition]'), ("jsonSetFPHA", 'Maybe[JSONSetFPHA]')])):  #60 (line in Coconut source)
    """
    data JSONSetOpts = JSONSetOpts {..}
    """  #66 (line in Coconut source)


    #: defaultJSONSetOpts :: JSONSetOpts
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('jsonSetCondition', 'jsonSetFPHA')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        jsonSetCondition: Maybe[JSONSetCondition]  #60 (line in Coconut source)
        jsonSetFPHA: Maybe[JSONSetFPHA]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jsonSetCondition, jsonSetFPHA,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls,  #60 (line in Coconut source)
        jsonSetCondition: Maybe[JSONSetCondition]=nothing,  #61 (line in Coconut source)
        jsonSetFPHA: Maybe[JSONSetFPHA]=nothing):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (jsonSetCondition, jsonSetFPHA))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #60 (line in Coconut source)
        _field_defaults = {"jsonSetCondition": __new__.__defaults__[0], "jsonSetFPHA": __new__.__defaults__[1]}  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jsonSetCondition', 'jsonSetFPHA'))  #60 (line in Coconut source)

defaultJSONSetOpts: JSONSetOpts = JSONSetOpts()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


class _coconut_union_JSONArrIndexOpts(_coconut.union_base):  #73 (line in Coconut source)
    """
    data JSONArrIndexOpts = JSONArrIndexAll | JSONArrIndexFrom Integer |
        JSONArrIndexFromTo Integer Integer
    """  #77 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JSONArrIndexAll], _coconut.typing.Type[JSONArrIndexFrom], _coconut.typing.Type[JSONArrIndexFromTo]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONArrIndexOpts]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('JSONArrIndexAll', 'JSONArrIndexFrom', 'JSONArrIndexFromTo')  #73 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JSONArrIndexOpts = _coconut.class_named(_coconut_py_str('JSONArrIndexOpts'))(_coconut_union_JSONArrIndexOpts)  #73 (line in Coconut source)
class JSONArrIndexAll(_coconut_union_JSONArrIndexOpts, _coconut.collections.namedtuple("JSONArrIndexAll", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class JSONArrIndexFrom(_coconut_union_JSONArrIndexOpts, _coconut.NamedTuple("JSONArrIndexFrom", [("start", 'int')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('start',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        start: int  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #79 (line in Coconut source)
class JSONArrIndexFromTo(_coconut_union_JSONArrIndexOpts, _coconut.NamedTuple("JSONArrIndexFromTo", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('start', 'end')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        start: int  #80 (line in Coconut source)
        end: int  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #80 (line in Coconut source)


#: defaultJSONArrIndexOpts :: JSONArrIndexOpts
if TYPE_CHECKING:  #73 (line in Coconut source)
    JSONArrIndexOpts = JSONArrIndexAll | JSONArrIndexFrom | JSONArrIndexFromTo  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_JSONArrIndexOpts.__union_variants__ = (JSONArrIndexAll, JSONArrIndexFrom, JSONArrIndexFromTo)  #73 (line in Coconut source)
    _coconut_union_JSONArrIndexOpts.__union__ = _coconut_union_JSONArrIndexOpts  #73 (line in Coconut source)
    JSONArrIndexOpts = _coconut_union_JSONArrIndexOpts  #73 (line in Coconut source)

defaultJSONArrIndexOpts: JSONArrIndexOpts = JSONArrIndexAll()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


def _jsonGetOptsToArgs(opts: JSONGetOpts) -> T.List[T.Any]:  #87 (line in Coconut source)
    return [  #88 (line in Coconut source)
        *option(opts.jsonGetIndent, "INDENT"),  #89 (line in Coconut source)
        *option(opts.jsonGetNewline, "NEWLINE"),  #90 (line in Coconut source)
        *option(opts.jsonGetSpace, "SPACE"),  #91 (line in Coconut source)
        *opts.jsonGetPaths]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jsonGetOptsToArgs)  #87 (line in Coconut source)


def _jsonSetOptsToArgs(opts: JSONSetOpts) -> T.List[T.Any]:  #96 (line in Coconut source)
    return [*option(opts.jsonSetCondition), *option(opts.jsonSetFPHA, "FPHA")]  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jsonSetOptsToArgs)  #96 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    def _jsonArrIndexOptsToArgs(x: JSONArrIndexOpts) -> T.List[T.Any]:  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(x, JSONArrIndexAll) or _coconut.isinstance(x, JSONArrIndexFrom) or _coconut.isinstance(x, JSONArrIndexFromTo):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(x)  #100 (line in Coconut source)
        if _coconut.isinstance(x, JSONArrIndexAll):  #102 (line in Coconut source)
            return []  #102 (line in Coconut source)
        if _coconut.isinstance(x, JSONArrIndexFrom):  #103 (line in Coconut source)
            _coconut_case_start_0 = x.start  #103 (line in Coconut source)
            return [_coconut_case_start_0,]  #103 (line in Coconut source)
        if _coconut.isinstance(x, JSONArrIndexFromTo):  #104 (line in Coconut source)
            _coconut_case_start_1 = x.start  #104 (line in Coconut source)
            stop = x.end  #104 (line in Coconut source)
            return [_coconut_case_start_1, stop]  #104 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'JSONArrIndexOpts', "return": 'T.List[T.Any]'})  #100 (line in Coconut source)
    def _jsonArrIndexOptsToArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_2:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, JSONArrIndexAll):  #102 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is JSONArrIndexAll and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, JSONArrIndexAll, 'JSONArrIndexAll', 0)  #102 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_2 = True  #102 (line in Coconut source)
            if _coconut_match_check_2:  #102 (line in Coconut source)

                return []  #102 (line in Coconut source)

        if not _coconut_match_check_2:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, JSONArrIndexFrom):  #103 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is JSONArrIndexFrom and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, JSONArrIndexFrom, 'JSONArrIndexFrom', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_2 = True  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                start = _coconut_match_set_name_start  #103 (line in Coconut source)

                return [start,]  #103 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, JSONArrIndexFromTo):  #104 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is JSONArrIndexFromTo and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, JSONArrIndexFromTo, 'JSONArrIndexFromTo', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_17[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_stop = _coconut_match_temp_17[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                start = _coconut_match_set_name_start  #104 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #104 (line in Coconut source)

                return [start, stop]  #104 (line in Coconut source)



        if _coconut_match_check_2 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _jsonArrIndexOptsToArgs', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def jsonArrappend(  #107 (line in Coconut source)
    key: ByteString,  #108 (line in Coconut source)
    path: ByteString,  #109 (line in Coconut source)
    values: _coconut.typing.Sequence[ByteString]  #110 (line in Coconut source)
    ) -> Returning[Reply]:  #111 (line in Coconut source)
    """
    jsonArrappend :: RedisCtx m f => ByteString -> ByteString -> NonEmpty ByteString -> m (f Reply)
    -- appends one or more JSON values into the array at path after the last
    --  element in it
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRAPPEND", key, path, *values])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrappend)  #107 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def jsonArrindexOpts(  #120 (line in Coconut source)
    key: ByteString,  #121 (line in Coconut source)
    path: ByteString,  #122 (line in Coconut source)
    value: ByteString,  #123 (line in Coconut source)
    opts: JSONArrIndexOpts  #124 (line in Coconut source)
    ) -> Returning[Reply]:  #125 (line in Coconut source)
    """
    jsonArrindexOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> JSONArrIndexOpts
        -> m (f Reply)
    -- returns the index of the first occurrence of a JSON scalar value in the
    --  array at path
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #132 (line in Coconut source)
        Reply, ["JSON.ARRINDEX", key, path, value, *_jsonArrIndexOptsToArgs(opts)])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrindexOpts)  #120 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def jsonArrindex(  #137 (line in Coconut source)
    key: ByteString,  #138 (line in Coconut source)
    path: ByteString,  #139 (line in Coconut source)
    value: ByteString  #140 (line in Coconut source)
    ) -> Returning[Reply]:  #141 (line in Coconut source)
    """
    jsonArrindex :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Reply)
    -- returns the index of the first occurrence of a JSON scalar value in the
    --  array at path
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(jsonArrindexOpts)(key, path, value, defaultJSONArrIndexOpts)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrindex)  #137 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def jsonArrlen(key: ByteString) -> Returning[Reply]:  #150 (line in Coconut source)
    """
    jsonArrlen :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns the length of the array at the root path
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRLEN", key])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrlen)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def jsonArrlenAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #158 (line in Coconut source)
    """
    jsonArrlenAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- returns the length of the array at path
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRLEN", key, path])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrlenAt)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def jsonArrinsert(  #166 (line in Coconut source)
    key: ByteString,  #167 (line in Coconut source)
    path: ByteString,  #168 (line in Coconut source)
    index: int,  #169 (line in Coconut source)
    values: _coconut.typing.Sequence[ByteString]  #170 (line in Coconut source)
    ) -> Returning[Reply]:  #171 (line in Coconut source)
    """
    jsonArrinsert :: RedisCtx m f => ByteString -> ByteString -> Integer -> NonEmpty ByteString -> m (f Reply)
    -- inserts the JSON scalar(s) value at the specified index in the array at path
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRINSERT", key, path, index, *values])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrinsert)  #166 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def jsonArrpop(key: ByteString) -> Returning[Reply]:  #179 (line in Coconut source)
    """
    jsonArrpop :: RedisCtx m f => ByteString -> m (f Reply)
    -- removes and returns the element at the end of the array at the root path
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRPOP", key])  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrpop)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def jsonArrpopAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #187 (line in Coconut source)
    """
    jsonArrpopAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- removes and returns the element at the end of the array at path
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRPOP", key, path])  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrpopAt)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def jsonArrpopAtIndex(  #195 (line in Coconut source)
    key: ByteString,  #196 (line in Coconut source)
    path: ByteString,  #197 (line in Coconut source)
    index: int  #198 (line in Coconut source)
    ) -> Returning[Reply]:  #199 (line in Coconut source)
    """
    jsonArrpopAtIndex :: RedisCtx m f => ByteString -> ByteString -> Integer -> m (f Reply)
    -- removes and returns the element at the specified index in the array at path
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRPOP", key, path, index])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrpopAtIndex)  #195 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def jsonArrtrim(  #207 (line in Coconut source)
    key: ByteString,  #208 (line in Coconut source)
    path: ByteString,  #209 (line in Coconut source)
    start: int,  #210 (line in Coconut source)
    stop: int  #211 (line in Coconut source)
    ) -> Returning[Reply]:  #212 (line in Coconut source)
    """
    jsonArrtrim :: RedisCtx m f => ByteString -> ByteString -> Integer -> Integer -> m (f Reply)
    -- trims the array at path to contain only the specified inclusive range of
    --  indices from start to stop
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.ARRTRIM", key, path, start, stop])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonArrtrim)  #207 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def jsonClear(key: ByteString) -> Returning[int]:  #221 (line in Coconut source)
    """
    jsonClear :: RedisCtx m f => ByteString -> m (f Integer)
    -- clears all values from an array or an object and sets numeric values at the
    --  root path to 0
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.CLEAR", key])  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonClear)  #221 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def jsonClearAt(key: ByteString, path: ByteString) -> Returning[int]:  #230 (line in Coconut source)
    """
    jsonClearAt :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- clears all values from an array or an object and sets numeric values at path
    --  to 0
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.CLEAR", key, path])  #236 (line in Coconut source)


#: jsonDebug :: RedisCtx m f => m (f Reply)
#:  -- executes the JSON debug container command
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonClearAt)  #230 (line in Coconut source)


jsonDebug: Returning[Reply] = sendRequest(Reply, ["JSON.DEBUG",])  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def jsonDebugMemory(key: ByteString) -> Returning[Reply]:  #244 (line in Coconut source)
    """
    jsonDebugMemory :: RedisCtx m f => ByteString -> m (f Reply)
    -- reports the size in bytes of a key at the root path
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.DEBUG", "MEMORY", key])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonDebugMemory)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def jsonDebugMemoryAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #252 (line in Coconut source)
    """
    jsonDebugMemoryAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- reports the size in bytes of a key at path
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.DEBUG", "MEMORY", key, path])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonDebugMemoryAt)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def jsonDel(key: ByteString) -> Returning[int]:  #260 (line in Coconut source)
    """
    jsonDel :: RedisCtx m f => ByteString -> m (f Integer)
    -- deletes a value at the root path
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.DEL", key])  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonDel)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def jsonDelAt(key: ByteString, path: ByteString) -> Returning[int]:  #268 (line in Coconut source)
    """
    jsonDelAt :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- deletes a value at path
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.DEL", key, path])  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonDelAt)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def jsonForget(key: ByteString) -> Returning[int]:  #276 (line in Coconut source)
    """
    jsonForget :: RedisCtx m f => ByteString -> m (f Integer)
    -- deletes a value at the root path
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.FORGET", key])  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonForget)  #276 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def jsonForgetAt(key: ByteString, path: ByteString) -> Returning[int]:  #284 (line in Coconut source)
    """
    jsonForgetAt :: RedisCtx m f => ByteString -> ByteString -> m (f Integer)
    -- deletes a value at path
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["JSON.FORGET", key, path])  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonForgetAt)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def jsonGetOpts(key: ByteString, opts: JSONGetOpts) -> Returning[Maybe[bytes]]:  #292 (line in Coconut source)
    """
    jsonGetOpts :: RedisCtx m f => ByteString -> JSONGetOpts -> m (f (Maybe ByteString))
    -- gets the value at one or more paths in JSON serialized form
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["JSON.GET", key, *_jsonGetOptsToArgs(opts)])  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonGetOpts)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def jsonGet(key: ByteString) -> Returning[Maybe[bytes]]:  #300 (line in Coconut source)
    """
    jsonGet :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- gets the value at the root path in JSON serialized form
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(jsonGetOpts)(key, defaultJSONGetOpts)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonGet)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def jsonMerge(  #308 (line in Coconut source)
    key: ByteString,  #309 (line in Coconut source)
    path: ByteString,  #310 (line in Coconut source)
    value: ByteString  #311 (line in Coconut source)
    ) -> Returning[Status]:  #312 (line in Coconut source)
    """
    jsonMerge :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Status)
    -- merges a given JSON value into matching paths
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["JSON.MERGE", key, path, value])  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonMerge)  #308 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def jsonMget(keys: _coconut.typing.Sequence[ByteString], path: ByteString) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #320 (line in Coconut source)
    """
    jsonMget :: RedisCtx m f => NonEmpty ByteString -> ByteString -> m (f [Maybe ByteString])
    -- returns the values at a path from one or more keys
    """  #324 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #325 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_0], ["JSON.MGET", *keys, path])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonMget)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def jsonMset(triplets: _coconut.typing.Sequence[(_coconut.typing.Tuple[ByteString, ByteString, ByteString])]) -> Returning[Status]:  #328 (line in Coconut source)
    """
    jsonMset :: RedisCtx m f => NonEmpty (ByteString, ByteString, ByteString) -> m (f Status)
    -- sets or updates the JSON value of one or more keys
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["JSON.MSET", *flatten(triplets)])  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonMset)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def jsonNumincrby(key: ByteString, path: ByteString, value: float) -> Returning[Reply]:  #336 (line in Coconut source)
    """
    jsonNumincrby :: RedisCtx m f => ByteString -> ByteString -> Double -> m (f Reply)
    -- increments the numeric value at path by a value
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.NUMINCRBY", key, path, value])  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonNumincrby)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def jsonNummultby(key: ByteString, path: ByteString, value: float) -> Returning[Reply]:  #344 (line in Coconut source)
    """
    jsonNummultby :: RedisCtx m f => ByteString -> ByteString -> Double -> m (f Reply)
    -- multiplies the numeric value at path by a value
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.NUMMULTBY", key, path, value])  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonNummultby)  #344 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def jsonObjkeys(key: ByteString) -> Returning[Reply]:  #352 (line in Coconut source)
    """
    jsonObjkeys :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns the key names of JSON objects at the root path
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.OBJKEYS", key])  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonObjkeys)  #352 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def jsonObjkeysAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #360 (line in Coconut source)
    """
    jsonObjkeysAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- returns the key names of JSON objects at path
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.OBJKEYS", key, path])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonObjkeysAt)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def jsonObjlen(key: ByteString) -> Returning[Reply]:  #368 (line in Coconut source)
    """
    jsonObjlen :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns the number of keys in JSON objects at the root path
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.OBJLEN", key])  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonObjlen)  #368 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def jsonObjlenAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #376 (line in Coconut source)
    """
    jsonObjlenAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- returns the number of keys in JSON objects at path
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.OBJLEN", key, path])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonObjlenAt)  #376 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def jsonResp(key: ByteString) -> Returning[Reply]:  #384 (line in Coconut source)
    """
    jsonResp :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns the JSON value at the root path in Redis Serialization Protocol
    --  (RESP)
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.RESP", key])  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonResp)  #384 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def jsonRespAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #393 (line in Coconut source)
    """
    jsonRespAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- returns the JSON value at path in Redis Serialization Protocol (RESP)
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.RESP", key, path])  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonRespAt)  #393 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def jsonSetOpts(  #401 (line in Coconut source)
    key: ByteString,  #402 (line in Coconut source)
    path: ByteString,  #403 (line in Coconut source)
    value: ByteString,  #404 (line in Coconut source)
    opts: JSONSetOpts  #405 (line in Coconut source)
    ) -> Returning[Maybe[Status]]:  #406 (line in Coconut source)
    """
    jsonSetOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> JSONSetOpts -> m (f
        (Maybe Status))
    -- sets or updates the JSON value at a path
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[Status], ["JSON.SET", key, path, value, *_jsonSetOptsToArgs(opts)])  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonSetOpts)  #401 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def jsonSet(  #415 (line in Coconut source)
    key: ByteString,  #416 (line in Coconut source)
    path: ByteString,  #417 (line in Coconut source)
    value: ByteString  #418 (line in Coconut source)
    ) -> Returning[Maybe[Status]]:  #419 (line in Coconut source)
    """
    jsonSet :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f (Maybe Status))
    -- sets or updates the JSON value at a path
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(jsonSetOpts)(key, path, value, defaultJSONSetOpts)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonSet)  #415 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def jsonStrappend(key: ByteString, value: ByteString) -> Returning[Reply]:  #427 (line in Coconut source)
    """
    jsonStrappend :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- appends a string to JSON strings at the root path
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.STRAPPEND", key, value])  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonStrappend)  #427 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def jsonStrappendAt(  #435 (line in Coconut source)
    key: ByteString,  #436 (line in Coconut source)
    path: ByteString,  #437 (line in Coconut source)
    value: ByteString  #438 (line in Coconut source)
    ) -> Returning[Reply]:  #439 (line in Coconut source)
    """
    jsonStrappendAt :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Reply)
    -- appends a string to JSON strings at path
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.STRAPPEND", key, path, value])  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonStrappendAt)  #435 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def jsonToggle(key: ByteString, path: ByteString) -> Returning[Reply]:  #447 (line in Coconut source)
    """
    jsonToggle :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- toggles a boolean value
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.TOGGLE", key, path])  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonToggle)  #447 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def jsonType(key: ByteString) -> Returning[Reply]:  #455 (line in Coconut source)
    """
    jsonType :: RedisCtx m f => ByteString -> m (f Reply)
    -- returns the type of the JSON value at the root path
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.TYPE", key])  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonType)  #455 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def jsonTypeAt(key: ByteString, path: ByteString) -> Returning[Reply]:  #463 (line in Coconut source)
    """
    jsonTypeAt :: RedisCtx m f => ByteString -> ByteString -> m (f Reply)
    -- returns the type of the JSON value at path
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Reply, ["JSON.TYPE", key, path])  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonTypeAt)  #463 (line in Coconut source)


__all__ = [  #471 (line in Coconut source)
    "JSONGetOpts",  #472 (line in Coconut source)
    "defaultJSONGetOpts",  #473 (line in Coconut source)
    "JSONSetCondition",  #474 (line in Coconut source)
    "JSONSetIfNotExists",  #475 (line in Coconut source)
    "JSONSetIfExists",  #476 (line in Coconut source)
    "JSONSetFPHA",  #477 (line in Coconut source)
    "JSONSetFP16",  #478 (line in Coconut source)
    "JSONSetBF16",  #479 (line in Coconut source)
    "JSONSetFP32",  #480 (line in Coconut source)
    "JSONSetFP64",  #481 (line in Coconut source)
    "JSONSetOpts",  #482 (line in Coconut source)
    "defaultJSONSetOpts",  #483 (line in Coconut source)
    "JSONArrIndexOpts",  #484 (line in Coconut source)
    "JSONArrIndexAll",  #485 (line in Coconut source)
    "JSONArrIndexFrom",  #486 (line in Coconut source)
    "JSONArrIndexFromTo",  #487 (line in Coconut source)
    "defaultJSONArrIndexOpts",  #488 (line in Coconut source)
    "jsonArrappend",  #489 (line in Coconut source)
    "jsonArrindexOpts",  #490 (line in Coconut source)
    "jsonArrindex",  #491 (line in Coconut source)
    "jsonArrlen",  #492 (line in Coconut source)
    "jsonArrlenAt",  #493 (line in Coconut source)
    "jsonArrinsert",  #494 (line in Coconut source)
    "jsonArrpop",  #495 (line in Coconut source)
    "jsonArrpopAt",  #496 (line in Coconut source)
    "jsonArrpopAtIndex",  #497 (line in Coconut source)
    "jsonArrtrim",  #498 (line in Coconut source)
    "jsonClear",  #499 (line in Coconut source)
    "jsonClearAt",  #500 (line in Coconut source)
    "jsonDebug",  #501 (line in Coconut source)
    "jsonDebugMemory",  #502 (line in Coconut source)
    "jsonDebugMemoryAt",  #503 (line in Coconut source)
    "jsonDel",  #504 (line in Coconut source)
    "jsonDelAt",  #505 (line in Coconut source)
    "jsonForget",  #506 (line in Coconut source)
    "jsonForgetAt",  #507 (line in Coconut source)
    "jsonGetOpts",  #508 (line in Coconut source)
    "jsonGet",  #509 (line in Coconut source)
    "jsonMerge",  #510 (line in Coconut source)
    "jsonMget",  #511 (line in Coconut source)
    "jsonMset",  #512 (line in Coconut source)
    "jsonNumincrby",  #513 (line in Coconut source)
    "jsonNummultby",  #514 (line in Coconut source)
    "jsonObjkeys",  #515 (line in Coconut source)
    "jsonObjkeysAt",  #516 (line in Coconut source)
    "jsonObjlen",  #517 (line in Coconut source)
    "jsonObjlenAt",  #518 (line in Coconut source)
    "jsonResp",  #519 (line in Coconut source)
    "jsonRespAt",  #520 (line in Coconut source)
    "jsonSetOpts",  #521 (line in Coconut source)
    "jsonSet",  #522 (line in Coconut source)
    "jsonStrappend",  #523 (line in Coconut source)
    "jsonStrappendAt",  #524 (line in Coconut source)
    "jsonToggle",  #525 (line in Coconut source)
    "jsonType",  #526 (line in Coconut source)
    "jsonTypeAt"]  #527 (line in Coconut source)
