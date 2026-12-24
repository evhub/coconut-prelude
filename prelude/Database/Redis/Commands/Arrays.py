#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb53b15b

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Arrays.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Arrays: sparse arrays (Redis 8.4).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #9 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #9 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #11 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #11 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #11 (line in Coconut source)
from prelude.Database.Redis.Types import option  #11 (line in Coconut source)
from prelude.Database.Redis.Types import record  #11 (line in Coconut source)


class _coconut_union_ARGrepPredicate(_coconut.union_base):  #14 (line in Coconut source)
    """
    data ARGrepPredicate = ARGrepExact ByteString | ARGrepMatch ByteString |
        ARGrepGlob ByteString | ARGrepRegex ByteString
    """  #18 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ARGrepExact], _coconut.typing.Type[ARGrepMatch], _coconut.typing.Type[ARGrepGlob], _coconut.typing.Type[ARGrepRegex]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ARGrepPredicate]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('ARGrepExact', 'ARGrepMatch', 'ARGrepGlob', 'ARGrepRegex')  #14 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ARGrepPredicate'))(_coconut_union_ARGrepPredicate)  #14 (line in Coconut source)
class ARGrepExact(_coconut_union_ARGrepPredicate, _coconut.typing.NamedTuple("ARGrepExact", [("x", 'ByteString')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        x: ByteString  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #19 (line in Coconut source)
class ARGrepMatch(_coconut_union_ARGrepPredicate, _coconut.typing.NamedTuple("ARGrepMatch", [("x", 'ByteString')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('x',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        x: ByteString  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #20 (line in Coconut source)
class ARGrepGlob(_coconut_union_ARGrepPredicate, _coconut.typing.NamedTuple("ARGrepGlob", [("x", 'ByteString')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('x',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        x: ByteString  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #21 (line in Coconut source)
class ARGrepRegex(_coconut_union_ARGrepPredicate, _coconut.typing.NamedTuple("ARGrepRegex", [("x", 'ByteString')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: ByteString  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #22 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    ARGrepPredicate = ARGrepExact | ARGrepMatch | ARGrepGlob | ARGrepRegex  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_ARGrepPredicate.__union_variants__ = (ARGrepExact, ARGrepMatch, ARGrepGlob, ARGrepRegex)  #14 (line in Coconut source)
    _coconut_union_ARGrepPredicate.__union__ = _coconut_union_ARGrepPredicate  #14 (line in Coconut source)
    ARGrepPredicate = _coconut_union_ARGrepPredicate  #14 (line in Coconut source)

class _coconut_union_ARGrepCombine(_coconut.union_base):  #25 (line in Coconut source)
    """
    data ARGrepCombine = ARGrepAnd | ARGrepOr
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ARGrepAnd], _coconut.typing.Type[ARGrepOr]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ARGrepCombine]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('ARGrepAnd', 'ARGrepOr')  #25 (line in Coconut source)

    if TYPE_CHECKING:  #33 (line in Coconut source)
        def __encode__(self: ARGrepCombine) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #33 (line in Coconut source)
                if _coconut.isinstance(self, ARGrepAnd) or _coconut.isinstance(self, ARGrepOr):  #33 (line in Coconut source)
                    pass  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #33 (line in Coconut source)
            if _coconut.isinstance(self, ARGrepAnd):  #35 (line in Coconut source)
                return b"AND"  #35 (line in Coconut source)
            if _coconut.isinstance(self, ARGrepOr):  #36 (line in Coconut source)
                return b"OR"  #36 (line in Coconut source)


            raise _coconut.NotImplementedError  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #33 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ARGrepAnd):  #35 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ARGrepAnd and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, ARGrepAnd, 'ARGrepAnd', 0)  #35 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)

                    return b"AND"  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ARGrepOr):  #36 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ARGrepOr and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, ARGrepOr, 'ARGrepOr', 0)  #36 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)

                    return b"OR"  #36 (line in Coconut source)



            if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ARGrepCombine'))(_coconut_union_ARGrepCombine)  #25 (line in Coconut source)
class ARGrepAnd(_coconut_union_ARGrepCombine, _coconut.collections.namedtuple("ARGrepAnd", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class ARGrepOr(_coconut_union_ARGrepCombine, _coconut.collections.namedtuple("ARGrepOr", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    ARGrepCombine = ARGrepAnd | ARGrepOr  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_ARGrepCombine.__union_variants__ = (ARGrepAnd, ARGrepOr)  #25 (line in Coconut source)
    _coconut_union_ARGrepCombine.__union__ = _coconut_union_ARGrepCombine  #25 (line in Coconut source)
    ARGrepCombine = _coconut_union_ARGrepCombine  #25 (line in Coconut source)

class ARGrepOpts(_coconut.typing.NamedTuple("ARGrepOpts", [("arGrepCombine", 'Maybe[ARGrepCombine]'), ("arGrepLimit", 'Maybe[int]'), ("arGrepNoCase", 'bool')])):  #39 (line in Coconut source)
    """
    data ARGrepOpts = ARGrepOpts {..}
    """  #46 (line in Coconut source)


#: defaultARGrepOpts :: ARGrepOpts
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('arGrepCombine', 'arGrepLimit', 'arGrepNoCase')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        arGrepCombine: Maybe[ARGrepCombine]  #39 (line in Coconut source)
        arGrepLimit: Maybe[int]  #39 (line in Coconut source)
        arGrepNoCase: bool  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arGrepCombine, arGrepLimit, arGrepNoCase,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        arGrepCombine: Maybe[ARGrepCombine]=nothing,  #40 (line in Coconut source)
        arGrepLimit: Maybe[int]=nothing,  #41 (line in Coconut source)
        arGrepNoCase: bool=False):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arGrepCombine, arGrepLimit, arGrepNoCase))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #39 (line in Coconut source)
        _field_defaults = {"arGrepCombine": __new__.__defaults__[0], "arGrepLimit": __new__.__defaults__[1], "arGrepNoCase": __new__.__defaults__[2]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arGrepCombine', 'arGrepLimit', 'arGrepNoCase'))  #39 (line in Coconut source)

defaultARGrepOpts: ARGrepOpts = ARGrepOpts()  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


class ARLastItemsOpts(_coconut.typing.NamedTuple("ARLastItemsOpts", [("arLastItemsReverse", 'bool')])):  #53 (line in Coconut source)
    """
    data ARLastItemsOpts = ARLastItemsOpts {..}
    """  #56 (line in Coconut source)


#: defaultARLastItemsOpts :: ARLastItemsOpts
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('arLastItemsReverse',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        arLastItemsReverse: bool  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arLastItemsReverse,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls, arLastItemsReverse: bool=False):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arLastItemsReverse,))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"arLastItemsReverse": __new__.__defaults__[0]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arLastItemsReverse',))  #53 (line in Coconut source)

defaultARLastItemsOpts: ARLastItemsOpts = ARLastItemsOpts()  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


class ARScanOpts(_coconut.typing.NamedTuple("ARScanOpts", [("arScanLimit", 'Maybe[int]')])):  #63 (line in Coconut source)
    """
    data ARScanOpts = ARScanOpts {..}
    """  #66 (line in Coconut source)


#: defaultARScanOpts :: ARScanOpts
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('arScanLimit',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        arScanLimit: Maybe[int]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arScanLimit,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    def __new__(cls, arScanLimit: Maybe[int]=nothing):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arScanLimit,))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #63 (line in Coconut source)
        _field_defaults = {"arScanLimit": __new__.__defaults__[0]}  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arScanLimit',))  #63 (line in Coconut source)

defaultARScanOpts: ARScanOpts = ARScanOpts()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


class ARIndexValuePairsResponse(_coconut.typing.NamedTuple("ARIndexValuePairsResponse", [("arIndexValuePairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]')])):  #73 (line in Coconut source)
    """
    data ARIndexValuePairsResponse = ARIndexValuePairsResponse {..}
    """  #76 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('arIndexValuePairs',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        arIndexValuePairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arIndexValuePairs,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ARIndexValuePairsResponse]:  #78 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]  #79 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ARIndexValuePairsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[int, bytes])]', _coconut_type_expr_0], r))  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arIndexValuePairs',))  #78 (line in Coconut source)

class ARInfoResponse(_coconut.typing.NamedTuple("ARInfoResponse", [("arInfoCount", 'int'), ("arInfoLength", 'int'), ("arInfoNextInsertIndex", 'int'), ("arInfoSlices", 'int'), ("arInfoDirectorySize", 'int'), ("arInfoSuperDirEntries", 'int'), ("arInfoSliceSize", 'int'), ("arInfoDenseSlices", 'Maybe[int]'), ("arInfoSparseSlices", 'Maybe[int]'), ("arInfoAvgDenseSize", 'Maybe[float]'), ("arInfoAvgDenseFill", 'Maybe[float]'), ("arInfoAvgSparseSize", 'Maybe[float]')])):  #83 (line in Coconut source)
    """
    data ARInfoResponse = ARInfoResponse {..}
    """  #99 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('arInfoCount', 'arInfoLength', 'arInfoNextInsertIndex', 'arInfoSlices', 'arInfoDirectorySize', 'arInfoSuperDirEntries', 'arInfoSliceSize', 'arInfoDenseSlices', 'arInfoSparseSlices', 'arInfoAvgDenseSize', 'arInfoAvgDenseFill', 'arInfoAvgSparseSize')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        arInfoCount: int  #83 (line in Coconut source)
        arInfoLength: int  #83 (line in Coconut source)
        arInfoNextInsertIndex: int  #83 (line in Coconut source)
        arInfoSlices: int  #83 (line in Coconut source)
        arInfoDirectorySize: int  #83 (line in Coconut source)
        arInfoSuperDirEntries: int  #83 (line in Coconut source)
        arInfoSliceSize: int  #83 (line in Coconut source)
        arInfoDenseSlices: Maybe[int]  #83 (line in Coconut source)
        arInfoSparseSlices: Maybe[int]  #83 (line in Coconut source)
        arInfoAvgDenseSize: Maybe[float]  #83 (line in Coconut source)
        arInfoAvgDenseFill: Maybe[float]  #83 (line in Coconut source)
        arInfoAvgSparseSize: Maybe[float]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arInfoCount, arInfoLength, arInfoNextInsertIndex, arInfoSlices, arInfoDirectorySize, arInfoSuperDirEntries, arInfoSliceSize, arInfoDenseSlices, arInfoSparseSlices, arInfoAvgDenseSize, arInfoAvgDenseFill, arInfoAvgSparseSize,) = _coconut.data_field_getters(12)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ARInfoResponse]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #101 (line in Coconut source)
            ARInfoResponse, [  #102 (line in Coconut source)
                "count",  #104 (line in Coconut source)
                "len",  #105 (line in Coconut source)
                "next-insert-index",  #106 (line in Coconut source)
                "slices",  #107 (line in Coconut source)
                "directory-size",  #108 (line in Coconut source)
                "super-dir-entries",  #109 (line in Coconut source)
                "slice-size",  #110 (line in Coconut source)
                "dense-slices",  #111 (line in Coconut source)
                "sparse-slices",  #112 (line in Coconut source)
                "avg-dense-size",  #113 (line in Coconut source)
                "avg-dense-fill",  #114 (line in Coconut source)
                "avg-sparse-size"],  #115 (line in Coconut source)
            r)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arInfoCount', 'arInfoLength', 'arInfoNextInsertIndex', 'arInfoSlices', 'arInfoDirectorySize', 'arInfoSuperDirEntries', 'arInfoSliceSize', 'arInfoDenseSlices', 'arInfoSparseSlices', 'arInfoAvgDenseSize', 'arInfoAvgDenseFill', 'arInfoAvgSparseSize'))  #101 (line in Coconut source)

class _coconut_union_AROpValue(_coconut.union_base):  #121 (line in Coconut source)
    """
    data AROpValue = AROpSum | AROpMin | AROpMax
    """  #124 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AROpSum], _coconut.typing.Type[AROpMin], _coconut.typing.Type[AROpMax]], ...]]'  #121 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AROpValue]]'  #121 (line in Coconut source)
    else:  #121 (line in Coconut source)
        _coconut_union_variants = ('AROpSum', 'AROpMin', 'AROpMax')  #121 (line in Coconut source)

    if TYPE_CHECKING:  #130 (line in Coconut source)
        def __encode__(self: AROpValue) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #130 (line in Coconut source)
                if _coconut.isinstance(self, AROpSum) or _coconut.isinstance(self, AROpMin) or _coconut.isinstance(self, AROpMax):  #130 (line in Coconut source)
                    pass  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #130 (line in Coconut source)
            if _coconut.isinstance(self, AROpSum):  #132 (line in Coconut source)
                return b"SUM"  #132 (line in Coconut source)
            if _coconut.isinstance(self, AROpMin):  #133 (line in Coconut source)
                return b"MIN"  #133 (line in Coconut source)
            if _coconut.isinstance(self, AROpMax):  #134 (line in Coconut source)
                return b"MAX"  #134 (line in Coconut source)


            raise _coconut.NotImplementedError  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #130 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #130 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #130 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            if not _coconut_match_check_1:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AROpSum):  #132 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AROpSum and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, AROpSum, 'AROpSum', 0)  #132 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_1 = True  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)

                    return b"SUM"  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, AROpMin):  #133 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is AROpMin and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, AROpMin, 'AROpMin', 0)  #133 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)

                    return b"MIN"  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, AROpMax):  #134 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is AROpMax and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, AROpMax, 'AROpMax', 0)  #134 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)

                    return b"MAX"  #134 (line in Coconut source)



            if _coconut_match_check_1 is False:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #121 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AROpValue'))(_coconut_union_AROpValue)  #121 (line in Coconut source)
class AROpSum(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpSum", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)

class AROpMin(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpMin", ()), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ()  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

class AROpMax(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpMax", ()), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ()  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    AROpValue = AROpSum | AROpMin | AROpMax  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    _coconut_union_AROpValue.__union_variants__ = (AROpSum, AROpMin, AROpMax)  #121 (line in Coconut source)
    _coconut_union_AROpValue.__union__ = _coconut_union_AROpValue  #121 (line in Coconut source)
    AROpValue = _coconut_union_AROpValue  #121 (line in Coconut source)

class _coconut_union_AROpCount(_coconut.union_base):  #137 (line in Coconut source)
    """
    data AROpCount = AROpAnd | AROpOr | AROpXor | AROpMatch ByteString | AROpUsed
    """  #140 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AROpAnd], _coconut.typing.Type[AROpOr], _coconut.typing.Type[AROpXor], _coconut.typing.Type[AROpMatch], _coconut.typing.Type[AROpUsed]], ...]]'  #137 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AROpCount]]'  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _coconut_union_variants = ('AROpAnd', 'AROpOr', 'AROpXor', 'AROpMatch', 'AROpUsed')  #137 (line in Coconut source)
_coconut.class_named(_coconut_py_str('AROpCount'))(_coconut_union_AROpCount)  #137 (line in Coconut source)
class AROpAnd(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpAnd", ()), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ()  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)

class AROpOr(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpOr", ()), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

class AROpXor(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpXor", ()), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ()  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)

class AROpMatch(_coconut_union_AROpCount, _coconut.typing.NamedTuple("AROpMatch", [("x", 'ByteString')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('x',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        x: ByteString  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #144 (line in Coconut source)
class AROpUsed(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpUsed", ()), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ()  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)



if TYPE_CHECKING:  #137 (line in Coconut source)
    AROpCount = AROpAnd | AROpOr | AROpXor | AROpMatch | AROpUsed  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _coconut_union_AROpCount.__union_variants__ = (AROpAnd, AROpOr, AROpXor, AROpMatch, AROpUsed)  #137 (line in Coconut source)
    _coconut_union_AROpCount.__union__ = _coconut_union_AROpCount  #137 (line in Coconut source)
    AROpCount = _coconut_union_AROpCount  #137 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def arcount(key: ByteString) -> Returning[int]:  #148 (line in Coconut source)
    """
    arcount :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the number of non-empty elements in an array
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARCOUNT", key])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcount)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def ardel(key: ByteString, indices: _coconut.typing.Sequence[int]) -> Returning[int]:  #156 (line in Coconut source)
    """
    ardel :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f Integer)
    -- deletes elements at the specified indices in an array
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARDEL", key, *indices])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ardel)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def argetrange(key: ByteString, start: int, end: int) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #164 (line in Coconut source)
    """
    argetrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [Maybe ByteString])
    -- gets values in a range of indices
    """  #168 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #169 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_1], ["ARGETRANGE", key, start, end])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argetrange)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def argrep(  #172 (line in Coconut source)
    key: ByteString,  #173 (line in Coconut source)
    start: ByteString,  #174 (line in Coconut source)
    end: ByteString,  #175 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate]  #176 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[int]]:  #177 (line in Coconut source)
    """
    argrep :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty ARGrepPredicate ->
        m (f [Integer])
    -- searches array elements in a range using textual predicates
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(argrepOpts)(key, start, end, predicates, defaultARGrepOpts)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrep)  #172 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    def _argrepPredicateArgs(predicate: ARGrepPredicate) -> T.List[T.Any]:  #186 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #186 (line in Coconut source)
            if _coconut.isinstance(predicate, ARGrepExact) or _coconut.isinstance(predicate, ARGrepMatch) or _coconut.isinstance(predicate, ARGrepGlob) or _coconut.isinstance(predicate, ARGrepRegex):  #186 (line in Coconut source)
                pass  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(predicate)  #186 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepExact):  #188 (line in Coconut source)
            _coconut_case_value_0 = predicate.x  #188 (line in Coconut source)
            return ["EXACT", _coconut_case_value_0]  #188 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepMatch):  #189 (line in Coconut source)
            _coconut_case_value_1 = predicate.x  #189 (line in Coconut source)
            return ["MATCH", _coconut_case_value_1]  #189 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepGlob):  #190 (line in Coconut source)
            _coconut_case_pattern__0 = predicate.x  #190 (line in Coconut source)
            return ["GLOB", _coconut_case_pattern__0]  #190 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepRegex):  #191 (line in Coconut source)
            _coconut_case_pattern__1 = predicate.x  #191 (line in Coconut source)
            return ["RE", _coconut_case_pattern__1]  #191 (line in Coconut source)


        raise _coconut.NotImplementedError  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_match_params('1 predicate', {"predicate": 'ARGrepPredicate', "return": 'T.List[T.Any]'})  #186 (line in Coconut source)
    def _argrepPredicateArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        if not _coconut_match_check_2:  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ARGrepExact):  #188 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ARGrepExact and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ARGrepExact, 'ARGrepExact', 1)  #188 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_11[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)
                value = _coconut_match_set_name_value  #188 (line in Coconut source)

                return ["EXACT", value]  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ARGrepMatch):  #189 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ARGrepMatch and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ARGrepMatch, 'ARGrepMatch', 1)  #189 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #189 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_13[0]  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                value = _coconut_match_set_name_value  #189 (line in Coconut source)

                return ["MATCH", value]  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ARGrepGlob):  #190 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ARGrepGlob and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, ARGrepGlob, 'ARGrepGlob', 1)  #190 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_pattern_ = _coconut_match_temp_15[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                pattern_ = _coconut_match_set_name_pattern_  #190 (line in Coconut source)

                return ["GLOB", pattern_]  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ARGrepRegex):  #191 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ARGrepRegex and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ARGrepRegex, 'ARGrepRegex', 1)  #191 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_pattern_ = _coconut_match_temp_17[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                pattern_ = _coconut_match_set_name_pattern_  #191 (line in Coconut source)

                return ["RE", pattern_]  #191 (line in Coconut source)



        if _coconut_match_check_2 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _argrepPredicateArgs', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




def _argrepOptsArgs(opts: ARGrepOpts) -> T.List[T.Any]:  #194 (line in Coconut source)
    return [  #195 (line in Coconut source)
        *option(opts.arGrepCombine),  #196 (line in Coconut source)
        *option(opts.arGrepLimit, "LIMIT"),  #197 (line in Coconut source)
        *flag(opts.arGrepNoCase, "NOCASE")]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argrepOptsArgs)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def argrepOpts(  #202 (line in Coconut source)
    key: ByteString,  #203 (line in Coconut source)
    start: ByteString,  #204 (line in Coconut source)
    end: ByteString,  #205 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate],  #206 (line in Coconut source)
    opts: ARGrepOpts  #207 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[int]]:  #208 (line in Coconut source)
    """
    argrepOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> ARGrepOpts -> m (f [Integer])
    -- searches array elements in a range using textual predicates
    """  #213 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #214 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2], [  #214 (line in Coconut source)
            "ARGREP",  #217 (line in Coconut source)
            key,  #218 (line in Coconut source)
            start,  #219 (line in Coconut source)
            end,  #220 (line in Coconut source)
            *flatten(map(_argrepPredicateArgs, predicates)),  #221 (line in Coconut source)
            *_argrepOptsArgs(opts)])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepOpts)  #202 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def argrepWithValues(  #227 (line in Coconut source)
    key: ByteString,  #228 (line in Coconut source)
    start: ByteString,  #229 (line in Coconut source)
    end: ByteString,  #230 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate]  #231 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #232 (line in Coconut source)
    """
    argrepWithValues :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> m (f ARIndexValuePairsResponse)
    -- searches array elements in a range and returns matching index-value pairs
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(argrepWithValuesOpts)(key, start, end, predicates, defaultARGrepOpts)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepWithValues)  #227 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def argrepWithValuesOpts(  #241 (line in Coconut source)
    key: ByteString,  #242 (line in Coconut source)
    start: ByteString,  #243 (line in Coconut source)
    end: ByteString,  #244 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate],  #245 (line in Coconut source)
    opts: ARGrepOpts  #246 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #247 (line in Coconut source)
    """
    argrepWithValuesOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> ARGrepOpts -> m (f ARIndexValuePairsResponse)
    -- searches array elements in a range and returns matching index-value pairs
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #253 (line in Coconut source)
        ARIndexValuePairsResponse, [  #254 (line in Coconut source)
            "ARGREP",  #256 (line in Coconut source)
            key,  #257 (line in Coconut source)
            start,  #258 (line in Coconut source)
            end,  #259 (line in Coconut source)
            *flatten(map(_argrepPredicateArgs, predicates)),  #260 (line in Coconut source)
            "WITHVALUES",  #261 (line in Coconut source)
            *_argrepOptsArgs(opts)])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepWithValuesOpts)  #241 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def arinfo(key: ByteString) -> Returning[ARInfoResponse]:  #267 (line in Coconut source)
    """
    arinfo :: RedisCtx m f => ByteString -> m (f ARInfoResponse)
    -- returns metadata about an array
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(ARInfoResponse, ["ARINFO", key])  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinfo)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def arinfoFull(key: ByteString) -> Returning[ARInfoResponse]:  #275 (line in Coconut source)
    """
    arinfoFull :: RedisCtx m f => ByteString -> m (f ARInfoResponse)
    -- returns extended metadata about an array
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(ARInfoResponse, ["ARINFO", key, "FULL"])  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinfoFull)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def arinsert(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #283 (line in Coconut source)
    """
    arinsert :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- inserts one or more values at consecutive indices
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARINSERT", key, *values])  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinsert)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def arlastitems(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #291 (line in Coconut source)
    """
    arlastitems :: RedisCtx m f => ByteString -> Integer -> m (f [Maybe ByteString])
    -- returns the most recently inserted elements
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(arlastitemsOpts)(key, count, defaultARLastItemsOpts)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlastitems)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def arlastitemsOpts(  #299 (line in Coconut source)
    key: ByteString,  #300 (line in Coconut source)
    count: int,  #301 (line in Coconut source)
    opts: ARLastItemsOpts  #302 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #303 (line in Coconut source)
    """
    arlastitemsOpts :: RedisCtx m f => ByteString -> Integer -> ARLastItemsOpts -> m (f [Maybe ByteString])
    -- returns the most recently inserted elements
    """  #307 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #308 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_3],  #308 (line in Coconut source)
        ["ARLASTITEMS", key, count, *flag(opts.arLastItemsReverse, "REV")])  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlastitemsOpts)  #299 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def arlen(key: ByteString) -> Returning[int]:  #314 (line in Coconut source)
    """
    arlen :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the length of an array (max index + 1)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARLEN", key])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlen)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def armget(key: ByteString, indices: _coconut.typing.Sequence[int]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #322 (line in Coconut source)
    """
    armget :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f [Maybe ByteString])
    -- gets values at multiple indices in an array
    """  #326 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #327 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_4], ["ARMGET", key, *indices])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(armget)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def arnext(key: ByteString) -> Returning[Maybe[int]]:  #330 (line in Coconut source)
    """
    arnext :: RedisCtx m f => ByteString -> m (f (Maybe Integer))
    -- returns the next index that `ARINSERT` would use
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["ARNEXT", key])  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arnext)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def aropValue(  #338 (line in Coconut source)
    key: ByteString,  #339 (line in Coconut source)
    start: int,  #340 (line in Coconut source)
    end: int,  #341 (line in Coconut source)
    operation: AROpValue  #342 (line in Coconut source)
    ) -> Returning[Maybe[bytes]]:  #343 (line in Coconut source)
    """
    aropValue :: RedisCtx m f => ByteString -> Integer -> Integer -> AROpValue -> m (f (Maybe ByteString))
    -- performs aggregate operations on array elements in a range and returns a
    --  string result
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["AROP", key, start, end, operation])  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aropValue)  #338 (line in Coconut source)


if TYPE_CHECKING:  #352 (line in Coconut source)
    def _aropCountArgs(operation: AROpCount) -> T.List[T.Any]:  #352 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #352 (line in Coconut source)
            if _coconut.isinstance(operation, AROpAnd) or _coconut.isinstance(operation, AROpOr) or _coconut.isinstance(operation, AROpXor) or _coconut.isinstance(operation, AROpMatch) or _coconut.isinstance(operation, AROpUsed):  #352 (line in Coconut source)
                pass  #352 (line in Coconut source)
            else:  #352 (line in Coconut source)
                _coconut.match_must_be_total(operation)  #352 (line in Coconut source)
        if _coconut.isinstance(operation, AROpAnd):  #354 (line in Coconut source)
            return ["AND",]  #354 (line in Coconut source)
        if _coconut.isinstance(operation, AROpOr):  #355 (line in Coconut source)
            return ["OR",]  #355 (line in Coconut source)
        if _coconut.isinstance(operation, AROpXor):  #356 (line in Coconut source)
            return ["XOR",]  #356 (line in Coconut source)
        if _coconut.isinstance(operation, AROpMatch):  #357 (line in Coconut source)
            value = operation.x  #357 (line in Coconut source)
            return ["MATCH", value]  #357 (line in Coconut source)
        if _coconut.isinstance(operation, AROpUsed):  #358 (line in Coconut source)
            return ["USED",]  #358 (line in Coconut source)


        raise _coconut.NotImplementedError  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    @_coconut_match_params('1 operation', {"operation": 'AROpCount', "return": 'T.List[T.Any]'})  #352 (line in Coconut source)
    def _aropCountArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #352 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #352 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #352 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #352 (line in Coconut source)
        if not _coconut_match_check_3:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AROpAnd):  #354 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AROpAnd and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, AROpAnd, 'AROpAnd', 0)  #354 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_3 = True  #354 (line in Coconut source)
            if _coconut_match_check_3:  #354 (line in Coconut source)

                return ["AND",]  #354 (line in Coconut source)

        if not _coconut_match_check_3:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AROpOr):  #355 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AROpOr and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, AROpOr, 'AROpOr', 0)  #355 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_3 = True  #355 (line in Coconut source)
            if _coconut_match_check_3:  #355 (line in Coconut source)

                return ["OR",]  #355 (line in Coconut source)

        if not _coconut_match_check_3:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AROpXor):  #356 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AROpXor and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, AROpXor, 'AROpXor', 0)  #356 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_3 = True  #356 (line in Coconut source)
            if _coconut_match_check_3:  #356 (line in Coconut source)

                return ["XOR",]  #356 (line in Coconut source)

        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, AROpMatch):  #357 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is AROpMatch and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, AROpMatch, 'AROpMatch', 1)  #357 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_25[0]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_match_check_3:  #357 (line in Coconut source)
                value = _coconut_match_set_name_value  #357 (line in Coconut source)

                return ["MATCH", value]  #357 (line in Coconut source)

        if not _coconut_match_check_3:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, AROpUsed):  #358 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is AROpUsed and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, AROpUsed, 'AROpUsed', 0)  #358 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_3 = True  #358 (line in Coconut source)
            if _coconut_match_check_3:  #358 (line in Coconut source)

                return ["USED",]  #358 (line in Coconut source)



        if _coconut_match_check_3 is False:  #352 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aropCountArgs', _coconut_match_args, _coconut_match_kwargs)  #352 (line in Coconut source)




@_coconut_tco  #361 (line in Coconut source)
def aropCount(  #361 (line in Coconut source)
    key: ByteString,  #362 (line in Coconut source)
    start: int,  #363 (line in Coconut source)
    end: int,  #364 (line in Coconut source)
    operation: AROpCount  #365 (line in Coconut source)
    ) -> Returning[Maybe[int]]:  #366 (line in Coconut source)
    """
    aropCount :: RedisCtx m f => ByteString -> Integer -> Integer -> AROpCount -> m (f (Maybe Integer))
    -- performs aggregate operations on array elements in a range and returns an
    --  integer result
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["AROP", key, start, end, *_aropCountArgs(operation)])  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aropCount)  #361 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def arring(key: ByteString, size: int, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #375 (line in Coconut source)
    """
    arring :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f Integer)
    -- inserts values into a ring buffer of specified size, wrapping and truncating
    --  as needed
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARRING", key, size, *values])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arring)  #375 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def arscan(  #384 (line in Coconut source)
    key: ByteString,  #385 (line in Coconut source)
    start: int,  #386 (line in Coconut source)
    end: int  #387 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #388 (line in Coconut source)
    """
    arscan :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f ARIndexValuePairsResponse)
    -- iterates existing elements in a range, returning index-value pairs
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(arscanOpts)(key, start, end, defaultARScanOpts)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arscan)  #384 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def arscanOpts(  #396 (line in Coconut source)
    key: ByteString,  #397 (line in Coconut source)
    start: int,  #398 (line in Coconut source)
    end: int,  #399 (line in Coconut source)
    opts: ARScanOpts  #400 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #401 (line in Coconut source)
    """
    arscanOpts :: RedisCtx m f => ByteString -> Integer -> Integer -> ARScanOpts -> m (f
        ARIndexValuePairsResponse)
    -- iterates existing elements in a range, returning index-value pairs
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #407 (line in Coconut source)
        ARIndexValuePairsResponse,  #408 (line in Coconut source)
        ["ARSCAN", key, start, end, *option(opts.arScanLimit, "LIMIT")])  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arscanOpts)  #396 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def arseek(key: ByteString, index: int) -> Returning[bool]:  #413 (line in Coconut source)
    """
    arseek :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- sets the `ARINSERT` / `ARRING` cursor to a specific index
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["ARSEEK", key, index])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arseek)  #413 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def arset(key: ByteString, index: int, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #421 (line in Coconut source)
    """
    arset :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f Integer)
    -- sets one or more contiguous values starting at an index in an array
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARSET", key, index, *values])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arset)  #421 (line in Coconut source)


__all__ = [  #429 (line in Coconut source)
    "ARGrepPredicate",  #430 (line in Coconut source)
    "ARGrepExact",  #431 (line in Coconut source)
    "ARGrepMatch",  #432 (line in Coconut source)
    "ARGrepGlob",  #433 (line in Coconut source)
    "ARGrepRegex",  #434 (line in Coconut source)
    "ARGrepCombine",  #435 (line in Coconut source)
    "ARGrepAnd",  #436 (line in Coconut source)
    "ARGrepOr",  #437 (line in Coconut source)
    "ARGrepOpts",  #438 (line in Coconut source)
    "defaultARGrepOpts",  #439 (line in Coconut source)
    "ARLastItemsOpts",  #440 (line in Coconut source)
    "defaultARLastItemsOpts",  #441 (line in Coconut source)
    "ARScanOpts",  #442 (line in Coconut source)
    "defaultARScanOpts",  #443 (line in Coconut source)
    "ARIndexValuePairsResponse",  #444 (line in Coconut source)
    "ARInfoResponse",  #445 (line in Coconut source)
    "AROpValue",  #446 (line in Coconut source)
    "AROpSum",  #447 (line in Coconut source)
    "AROpMin",  #448 (line in Coconut source)
    "AROpMax",  #449 (line in Coconut source)
    "AROpCount",  #450 (line in Coconut source)
    "AROpAnd",  #451 (line in Coconut source)
    "AROpOr",  #452 (line in Coconut source)
    "AROpXor",  #453 (line in Coconut source)
    "AROpMatch",  #454 (line in Coconut source)
    "AROpUsed",  #455 (line in Coconut source)
    "arcount",  #456 (line in Coconut source)
    "ardel",  #457 (line in Coconut source)
    "argetrange",  #458 (line in Coconut source)
    "argrep",  #459 (line in Coconut source)
    "argrepOpts",  #460 (line in Coconut source)
    "argrepWithValues",  #461 (line in Coconut source)
    "argrepWithValuesOpts",  #462 (line in Coconut source)
    "arinfo",  #463 (line in Coconut source)
    "arinfoFull",  #464 (line in Coconut source)
    "arinsert",  #465 (line in Coconut source)
    "arlastitems",  #466 (line in Coconut source)
    "arlastitemsOpts",  #467 (line in Coconut source)
    "arlen",  #468 (line in Coconut source)
    "armget",  #469 (line in Coconut source)
    "arnext",  #470 (line in Coconut source)
    "aropValue",  #471 (line in Coconut source)
    "aropCount",  #472 (line in Coconut source)
    "arring",  #473 (line in Coconut source)
    "arscan",  #474 (line in Coconut source)
    "arscanOpts",  #475 (line in Coconut source)
    "arseek",  #476 (line in Coconut source)
    "arset"]  #477 (line in Coconut source)
