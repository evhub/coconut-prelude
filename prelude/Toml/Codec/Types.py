#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e3e7bc8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Toml/Codec/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.Types (the tomland package): how to read a type from TOML, and to
write it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import ap  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #10 (line in Coconut source)
from prelude.Validation import Failure  #11 (line in Coconut source)
from prelude.Validation import Success  #11 (line in Coconut source)
from prelude.Validation import Validation  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_TomlState(_coconut.typing.Tuple['_coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('unTomlState',)  #14 (line in Coconut source)
        def __new__(cls, unTomlState: '_coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def unTomlState(self) -> '_coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_TomlState(_coconut.NamedTuple("TomlState", [("unTomlState", '_coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class TomlState(_coconut_data_fields_TomlState[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    newtype TomlState a = TomlState {unTomlState :: TOML -> (Maybe a, TOML)}
    -- adds something to a document, unless it can't
    """  #18 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('unTomlState',)  #14 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        unTomlState: _coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTomlState,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #14 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #14 (line in Coconut source)
        __iter_getitem__ = None  #14 (line in Coconut source)

    @staticmethod  #19 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> TomlState[_coconut_typevar_B_0]:  #20 (line in Coconut source)
        return TomlState(lambda toml: (Just(x), toml))  #20 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> TomlState[_coconut_typevar_B_1]:  #22 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #23 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
            if TYPE_CHECKING:  #23 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #23 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut.unmatched  #23 (line in Coconut source)
                x = _coconut.unmatched  #23 (line in Coconut source)
                toml = _coconut.unmatched  #23 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #23 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #23 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, toml))', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #23 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #23 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, toml))', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #23 (line in Coconut source)
            _coconut_match_set_name_toml = _coconut_match_temp_0[1]  #23 (line in Coconut source)
            if _coconut_match_kwargs:  #23 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, toml))', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)
            x = _coconut_match_set_name_x  #23 (line in Coconut source)
            toml = _coconut_match_set_name_toml  #23 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #23 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, toml))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #23 (line in Coconut source)
            return ((fmap)(func, x), toml)  #23 (line in Coconut source)

        return TomlState(_coconut_base_compose(self.unTomlState, ((_coconut_lambda_0), 0, False)))  #23 (line in Coconut source)


    def __ap__(self, other: T.Any) -> TomlState[T.Any]:  #25 (line in Coconut source)
        """Goes on with other even if there's nothing here, as tomland's does."""  #26 (line in Coconut source)
        return TomlState(_coconut_base_compose(self.unTomlState, (_coconut_partial(_applied, (asTypeOf)(other, _done)), 0, False)))  #27 (line in Coconut source)


    def __bind__(  #29 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #30 (line in Coconut source)
        TomlState[_coconut_typevar_B_2]]) -> TomlState[_coconut_typevar_B_2]:  #29 (line in Coconut source)
        return TomlState(  #29 (line in Coconut source)
            _coconut_base_compose(self.unTomlState, (_coconut_partial(_continued, func), 0, False)))  #30 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __empty__() -> TomlState[T.Any]:  #34 (line in Coconut source)
        return TomlState(lambda toml: (nothing, toml))  #34 (line in Coconut source)


    def __alt__(  #36 (line in Coconut source)
        self,  #37 (line in Coconut source)
        other:  #38 (line in Coconut source)
        TomlState[_coconut_typevar_B_3]) -> TomlState[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #36 (line in Coconut source)
        return TomlState(lambda toml:  #36 (line in Coconut source)
            (done if (isinstance)((done := self.unTomlState(toml))[0], Just) else  #37 (line in Coconut source)
            ((asTypeOf)(other, _done)).unTomlState(toml)))  #38 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __state__(func: _coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[T.Any, TOML])]) -> TomlState[T.Any]:  #42 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #42 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #42 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #42 (line in Coconut source)
                x = _coconut.unmatched  #43 (line in Coconut source)
                rest = _coconut.unmatched  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #42 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #42 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #42 (line in Coconut source)
            if _coconut_match_kwargs:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
            x = _coconut_match_set_name_x  #42 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #42 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #42 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
            return (Just(x), rest)  #43 (line in Coconut source)

        return TomlState(  #42 (line in Coconut source)
            _coconut_base_compose(func, ((_coconut_lambda_1), 0, False)))  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTomlState',))  #42 (line in Coconut source)

def _applied(  #47 (line in Coconut source)
    other: TomlState[T.Any],  #48 (line in Coconut source)
    done: (_coconut.typing.Tuple[Maybe[T.Any], TOML])) -> (  #49 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[T.Any], TOML]):  #50 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_toml_0 = other.unTomlState(done[1])  #52 (line in Coconut source)


    return ((ap)(done[0], _coconut_where_x_0), _coconut_where_toml_0)  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #47 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _continued(  #55 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #56 (line in Coconut source)
    done: (_coconut.typing.Tuple[Maybe[T.Any], TOML])) -> (  #57 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[T.Any], TOML]):  #58 (line in Coconut source)
    if (isinstance)(done[0], Just):  #61 (line in Coconut source)
        return _coconut_tail_call_of(((asTypeOf)(func(done[0].x), _done)).unTomlState)(done[1])  #60 (line in Coconut source)
    return done  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continued)  #55 (line in Coconut source)


_done: TomlState[T.Any] = TomlState.__pure__(())  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)

def eitherToTomlState(e: Either[T.Any, _coconut_typevar_A_1]) -> TomlState[_coconut_typevar_A_1]:  #69 (line in Coconut source)
    """
    eitherToTomlState :: Either e a -> TomlState a
    """  #72 (line in Coconut source)
    return TomlState(lambda toml: (Just(e.x) if (isinstance)(e, Right) else nothing, toml))  #73 (line in Coconut source)


#: type TomlEnv a = TOML -> Validation [TomlDecodeError] a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherToTomlState)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    TomlEnv = _coconut.TypeAliasType("TomlEnv", '_coconut.typing.Callable[[TOML], Validation[T.List[T.Any], _coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    TomlEnv = _coconut_type_alias('TomlEnv', '_coconut.typing.Callable[[TOML], Validation[T.List[T.Any], _coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #77 (line in Coconut source)



_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #105 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.typing.Tuple['_coconut.typing.Callable[[TOML], T.Any]', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #80 (line in Coconut source)
        __match_args__ = ('codecRead', 'codecWrite')  #80 (line in Coconut source)
        def __new__(cls, codecRead: '_coconut.typing.Callable[[TOML], T.Any]', codecWrite: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'Codec[_coconut.typing.Any, _coconut.typing.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def codecRead(self) -> '_coconut.typing.Callable[[TOML], T.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def codecWrite(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.NamedTuple("Codec", [("codecRead", '_coconut.typing.Callable[[TOML], T.Any]'), ("codecWrite", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class Codec(_coconut_data_fields_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #80 (line in Coconut source)
    """
    data Codec i o = Codec {codecRead :: TomlEnv o, codecWrite :: i -> TomlState o}
    -- it's an Applicative, for the parts of a type, and an Alternative, for
    --  its constructors
    """  #85 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('codecRead', 'codecWrite')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        codecRead: _coconut.typing.Callable[[TOML], T.Any]  #80 (line in Coconut source)
        codecWrite: _coconut.typing.Callable[[T.Any], T.Any]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (codecRead, codecWrite,) = _coconut.data_field_getters(2)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    @staticmethod  #87 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> Codec[T.Any, _coconut_typevar_B_4]:  #88 (line in Coconut source)
        return Codec(  #88 (line in Coconut source)
            lambda _: Success(x), lambda _: TomlState.__pure__(x))  #89 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_B_5]) -> Codec[_coconut_typevar_I_0, _coconut_typevar_B_5]:  #92 (line in Coconut source)
        return Codec(_coconut_base_compose(self.codecRead, (_coconut_partial(fmap, func), 0, False)), _coconut_base_compose(self.codecWrite, (_coconut_partial(fmap, func), 0, False)))  #93 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Codec[_coconut_typevar_I_0, T.Any]:  #95 (line in Coconut source)
        return Codec(  #95 (line in Coconut source)
            lambda toml: _read(self, toml).__ap__(_read(other, toml)),  #96 (line in Coconut source)
            lambda x: _written(self, x).__ap__(_written(other, x)))  #97 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    def __empty__() -> Codec[T.Any, T.Any]:  #101 (line in Coconut source)
        return Codec(  #101 (line in Coconut source)
            lambda _: Failure([]), lambda _: TomlState.__empty__())  #102 (line in Coconut source)


    def __alt__(self, other: Codec[_coconut_typevar_I_0, _coconut_typevar_B_6]) -> Codec[_coconut_typevar_I_0, _coconut.Union[_coconut_typevar_O_0, _coconut_typevar_B_6]]:  #105 (line in Coconut source)
        return Codec(  #105 (line in Coconut source)
            lambda toml: _read(self, toml).__alt__(_read(other, toml)),  #106 (line in Coconut source)
            lambda x: _written(self, x).__alt__(_written(other, x)))  #107 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('codecRead', 'codecWrite'))  #105 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def _read(codec: Codec[T.Any, T.Any], toml: TOML) -> Validation[T.List[T.Any], T.Any]:  #111 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(codec.codecRead(toml), Success(()))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #111 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _written(codec: Codec[T.Any, T.Any], x: T.Any) -> TomlState[T.Any]:  #115 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(codec.codecWrite(x), _done)  #116 (line in Coconut source)


#: type TomlCodec a = Codec a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #115 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #121 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    TomlCodec = _coconut.TypeAliasType("TomlCodec", 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    TomlCodec = _coconut_type_alias('TomlCodec', 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #121 (line in Coconut source)



__all__ = [  #124 (line in Coconut source)
    "TomlState",  #125 (line in Coconut source)
    "eitherToTomlState",  #126 (line in Coconut source)
    "Codec",  #127 (line in Coconut source)
    "TomlEnv",  #128 (line in Coconut source)
    "TomlCodec"]  #129 (line in Coconut source)
