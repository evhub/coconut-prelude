#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5793c2cc

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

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
    class _coconut_data_fields_TomlState(_coconut.typing.NamedTuple("TomlState", [("unTomlState", '_coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        unTomlState: _coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], TOML])]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTomlState,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    @staticmethod  #19 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> TomlState[_coconut_typevar_B_0]:  #20 (line in Coconut source)
        return TomlState(lambda toml: (Just(x), toml))  #20 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> TomlState[_coconut_typevar_B_1]:  #22 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #23 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
            _coconut_match_check_0 = False  #23 (line in Coconut source)
            if TYPE_CHECKING:  #23 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #23 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_sentinel  #23 (line in Coconut source)
                x = _coconut_sentinel  #23 (line in Coconut source)
                toml = _coconut_sentinel  #23 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #23 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
            if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #23 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #23 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #23 (line in Coconut source)
                    _coconut_match_set_name_toml = _coconut_match_temp_0[1]  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                x = _coconut_match_set_name_x  #23 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #23 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #23 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'TomlState(self.unTomlState ..> (def ((x, toml)) => (x |> fmap$(func), toml)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #23 (line in Coconut source)
            if _coconut_match_check_0 is False:  #23 (line in Coconut source)
                raise _coconut_FunctionMatchError('TomlState(self.unTomlState ..> (def ((x, toml)) => (x |> fmap$(func), toml)))', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)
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
        TomlState[_coconut_typevar_B_3]) -> TomlState[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #36 (line in Coconut source)
        return TomlState(lambda toml:  #36 (line in Coconut source)
            (done if (isinstance)((done := self.unTomlState(toml))[0], Just) else  #37 (line in Coconut source)
            ((asTypeOf)(other, _done)).unTomlState(toml)))  #38 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __state__(func: _coconut.typing.Callable[[TOML], (_coconut.typing.Tuple[T.Any, TOML])]) -> TomlState[T.Any]:  #42 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #42 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
            _coconut_match_check_1 = False  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #42 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #42 (line in Coconut source)
                x = _coconut_sentinel  #42 (line in Coconut source)
                rest = _coconut_sentinel  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #42 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #42 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_1 = True  #42 (line in Coconut source)
            if _coconut_match_check_1:  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #42 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #42 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __state__(func: TOML -> (T.Any; TOML)) -> TomlState[T.Any] = TomlState(func ..> (def ((x, rest)) => (Just(x), rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
            if _coconut_match_check_1 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('def __state__(func: TOML -> (T.Any; TOML)) -> TomlState[T.Any] = TomlState(func ..> (def ((x, rest)) => (Just(x), rest)))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
            return (Just(x), rest)  #42 (line in Coconut source)

        return TomlState(_coconut_base_compose(func, ((_coconut_lambda_1), 0, False)))  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTomlState',))  #42 (line in Coconut source)

def _applied(other: TomlState[T.Any], done: (_coconut.typing.Tuple[Maybe[T.Any], TOML])) -> (_coconut.typing.Tuple[Maybe[T.Any], TOML]):  #45 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_toml_0 = other.unTomlState(done[1])  #47 (line in Coconut source)


    return ((ap)(done[0], _coconut_where_x_0), _coconut_where_toml_0)  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #45 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _continued(func: _coconut.typing.Callable[[T.Any], T.Any], done: (_coconut.typing.Tuple[Maybe[T.Any], TOML])) -> (_coconut.typing.Tuple[Maybe[T.Any], TOML]):  #50 (line in Coconut source)
    if (isinstance)(done[0], Just):  #53 (line in Coconut source)
        return _coconut_tail_call_of(((asTypeOf)(func(done[0].x), _done)).unTomlState)(done[1])  #52 (line in Coconut source)
    return done  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continued)  #50 (line in Coconut source)


_done: TomlState[T.Any] = TomlState.__pure__(())  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

def eitherToTomlState(e: Either[T.Any, _coconut_typevar_A_1]) -> TomlState[_coconut_typevar_A_1]:  #61 (line in Coconut source)
    """
    eitherToTomlState :: Either e a -> TomlState a
    """  #64 (line in Coconut source)
    return TomlState(lambda toml: (Just(e.x) if (isinstance)(e, Right) else nothing, toml))  #65 (line in Coconut source)


#: type TomlEnv a = TOML -> Validation [TomlDecodeError] a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherToTomlState)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    TomlEnv = _coconut.TypeAliasType("TomlEnv", '_coconut.typing.Callable[[TOML], Validation[T.List[T.Any], _coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    TomlEnv = _coconut_type_alias('TomlEnv', '_coconut.typing.Callable[[TOML], Validation[T.List[T.Any], _coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #69 (line in Coconut source)



_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.typing.Tuple['_coconut.typing.Callable[[TOML], T.Any]', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #72 (line in Coconut source)
        __match_args__ = ('codecRead', 'codecWrite')  #72 (line in Coconut source)
        def __new__(cls, codecRead: '_coconut.typing.Callable[[TOML], T.Any]', codecWrite: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'Codec[_coconut.typing.Any, _coconut.typing.Any]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def codecRead(self) -> '_coconut.typing.Callable[[TOML], T.Any]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def codecWrite(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    class _coconut_data_fields_Codec(_coconut.typing.NamedTuple("Codec", [("codecRead", '_coconut.typing.Callable[[TOML], T.Any]'), ("codecWrite", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #72 (line in Coconut source)
        __slots__ = ()  #72 (line in Coconut source)
class Codec(_coconut_data_fields_Codec[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #72 (line in Coconut source)
    """
    data Codec i o = Codec {codecRead :: TomlEnv o, codecWrite :: i -> TomlState o}
    -- it's an Applicative, for the parts of a type, and an Alternative, for
    --  its constructors
    """  #77 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('codecRead', 'codecWrite')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        codecRead: _coconut.typing.Callable[[TOML], T.Any]  #72 (line in Coconut source)
        codecWrite: _coconut.typing.Callable[[T.Any], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (codecRead, codecWrite,) = _coconut.data_field_getters(2)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    @staticmethod  #78 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> Codec[T.Any, _coconut_typevar_B_4]:  #79 (line in Coconut source)
        return Codec(  #79 (line in Coconut source)
            lambda _: Success(x), lambda _: TomlState.__pure__(x))  #80 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_B_5]) -> Codec[_coconut_typevar_I_0, _coconut_typevar_B_5]:  #83 (line in Coconut source)
        return Codec(_coconut_base_compose(self.codecRead, (_coconut_partial(fmap, func), 0, False)), _coconut_base_compose(self.codecWrite, (_coconut_partial(fmap, func), 0, False)))  #84 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Codec[_coconut_typevar_I_0, T.Any]:  #86 (line in Coconut source)
        return Codec(  #86 (line in Coconut source)
            lambda toml: _read(self, toml).__ap__(_read(other, toml)),  #87 (line in Coconut source)
            lambda x: _written(self, x).__ap__(_written(other, x)))  #88 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __empty__() -> Codec[T.Any, T.Any]:  #92 (line in Coconut source)
        return Codec(  #92 (line in Coconut source)
            lambda _: Failure([]), lambda _: TomlState.__empty__())  #93 (line in Coconut source)


    def __alt__(self, other: Codec[_coconut_typevar_I_0, _coconut_typevar_B_6]) -> Codec[_coconut_typevar_I_0, _coconut.typing.Union[_coconut_typevar_O_0, _coconut_typevar_B_6]]:  #96 (line in Coconut source)
        return Codec(  #96 (line in Coconut source)
            lambda toml: _read(self, toml).__alt__(_read(other, toml)),  #97 (line in Coconut source)
            lambda x: _written(self, x).__alt__(_written(other, x)))  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('codecRead', 'codecWrite'))  #96 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def _read(codec: Codec[T.Any, T.Any], toml: TOML) -> Validation[T.List[T.Any], T.Any]:  #102 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(codec.codecRead(toml), Success(()))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #102 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _written(codec: Codec[T.Any, T.Any], x: T.Any) -> TomlState[T.Any]:  #106 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(codec.codecWrite(x), _done)  #107 (line in Coconut source)


#: type TomlCodec a = Codec a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #106 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    TomlCodec = _coconut.TypeAliasType("TomlCodec", 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    TomlCodec = _coconut_type_alias('TomlCodec', 'Codec[_coconut_typevar_A_3, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #112 (line in Coconut source)



__all__ = [  #115 (line in Coconut source)
    "TomlState",  #116 (line in Coconut source)
    "eitherToTomlState",  #117 (line in Coconut source)
    "Codec",  #118 (line in Coconut source)
    "TomlEnv",  #119 (line in Coconut source)
    "TomlCodec"]  #120 (line in Coconut source)
