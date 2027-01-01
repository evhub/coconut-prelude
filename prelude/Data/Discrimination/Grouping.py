#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5a83c63

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Discrimination/Grouping.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Discrimination.Grouping: putting what's equal together, in one pass over a
list, wherever in it the equal elements are.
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

from prelude.base.classes import _is_plain_tuple  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Hashable]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __match_args__ = ('getKey',)  #12 (line in Coconut source)
        def __new__(cls, getKey: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Hashable]'):  #12 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def getKey(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Hashable]':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut.NamedTuple("Group", [("getKey", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Hashable]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __slots__ = ()  #12 (line in Coconut source)
class Group(_coconut_data_fields_Group[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    """
    newtype Group a = Group { getGroup :: forall m b. PrimMonad m => (b -> m (b -> m ())) -> m (a -> b -> m ()) }
    -- a way to tell which values belong together: those whose getKeys are
    --  equal. It's Divisible and Decidable, so the ones for a type's parts
    --  can be made into one for all of it.
    """  #18 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('getKey',)  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        getKey: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Hashable]  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getKey,) = _coconut.data_field_getters(1)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_A_0]) -> Group[_coconut_typevar_B_0]:  #20 (line in Coconut source)
        return Group(_coconut_base_compose(func, (self.getKey, 0, False)))  #20 (line in Coconut source)


    @staticmethod  #22 (line in Coconut source)
    def __conquer__() -> Group[T.Any]:  #23 (line in Coconut source)
        return Group(const(()))  #23 (line in Coconut source)


    def __divide__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], other: T.Any) -> Group[T.Any]:  #25 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #26 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
            if TYPE_CHECKING:  #26 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #26 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #26 (line in Coconut source)
                x = _coconut.unmatched  #26 (line in Coconut source)
                y = _coconut.unmatched  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #26 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #26 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #26 (line in Coconut source)
            if _coconut_match_kwargs:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            x = _coconut_match_set_name_x  #26 (line in Coconut source)
            y = _coconut_match_set_name_y  #26 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #26 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #26 (line in Coconut source)
            return (self.getKey(x), other.getKey(y))  #26 (line in Coconut source)

        return Group(_coconut_base_compose(func, ((_coconut_lambda_0), 0, False)))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __lose__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Group[T.Any]:  #29 (line in Coconut source)
        return Group(func)  #29 (line in Coconut source)


    def __choose__(self, func: _coconut.typing.Callable[[T.Any], T.Any], other: T.Any) -> Group[T.Any]:  #31 (line in Coconut source)
        return Group(_coconut_base_compose(func, (_coconut_partial(_either_key, self.getKey, other.getKey), 0, False)))  #32 (line in Coconut source)


    def __mappend__(self, other: Group[T.Any]) -> Group[_coconut_typevar_A_0]:  #34 (line in Coconut source)
        return Group(lambda x: (self.getKey(x), other.getKey(x)))  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __mempty__() -> Group[T.Any]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(Group.__conquer__)()  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getKey',))  #38 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    def _either_key(on_left: _coconut.typing.Callable[[T.Any], T.Hashable], on_right: _coconut.typing.Callable[[T.Any], T.Hashable], x: Either[T.Any, T.Any]) -> T.Hashable:  #41 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #41 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #41 (line in Coconut source)
                pass  #41 (line in Coconut source)
            else:  #41 (line in Coconut source)
                _coconut.match_must_be_total(x)  #41 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #47 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #47 (line in Coconut source)
            return (0, on_left(_coconut_case_x_0))  #47 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #48 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #48 (line in Coconut source)
            return (1, on_right(y))  #48 (line in Coconut source)


        raise _coconut.NotImplementedError  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_match_params('3 on_left, on_right, x', {"on_left": '_coconut.typing.Callable[[T.Any], T.Hashable]', "on_right": '_coconut.typing.Callable[[T.Any], T.Hashable]', "x": 'Either[T.Any, T.Any]', "return": 'T.Hashable'})  #41 (line in Coconut source)
    def _either_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_left" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                _coconut_match_set_name_on_left = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #47 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #47 (line in Coconut source)
                        _coconut_match_check_0 = None  #47 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                on_left = _coconut_match_set_name_on_left  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)

                return (0, on_left(x))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_right" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                _coconut_match_set_name_on_right = _coconut_match_args[1]  #48 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #48 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_4[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #48 (line in Coconut source)
                        _coconut_match_check_0 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                on_right = _coconut_match_set_name_on_right  #48 (line in Coconut source)
                y = _coconut_match_set_name_y  #48 (line in Coconut source)

                return (1, on_right(y))  #48 (line in Coconut source)



        if not _coconut_match_check_0:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _either_key', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #41 (line in Coconut source)




if TYPE_CHECKING:  #51 (line in Coconut source)
    def _hashable(x: T.Any) -> T.Hashable:  #51 (line in Coconut source)
        """Something hashable that's equal for the same values, even if they have lists in them."""  #51 (line in Coconut source)

        _coconut_case_x_1 = x  #54 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_1, list) or _is_plain_tuple(_coconut_case_x_1):  #54 (line in Coconut source)
            return tuple(map(_hashable, _coconut_case_x_1))  #54 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #55 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #55 (line in Coconut source)
            return (type(_coconut_case_x_2), *map(_hashable, _coconut_case_x_2))  #55 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #56 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #56 (line in Coconut source)
            return frozenset(((key, _hashable(value)) for key, value in _coconut_case_x_3.items()))  #57 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.AbstractSet, _coconut.typing.cast(T.AbstractSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #58 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #58 (line in Coconut source)
            return frozenset(_coconut_case_x_4)  #58 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #59 (line in Coconut source)
        return _coconut_case_x_5  #59 (line in Coconut source)


#: grouping :: Grouping a => Group a
#: -- for any values with ==, including lists and mappings
else:  #51 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Hashable'})  #51 (line in Coconut source)
    def _hashable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """Something hashable that's equal for the same values, even if they have lists in them."""  #51 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                if (_coconut.isinstance)(x, list) or _is_plain_tuple(x):  #54 (line in Coconut source)

                    return tuple(map(_hashable, x))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_1 = False  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, tuple):  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)

                return (type(x), *map(_hashable, x))  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, T.Mapping):  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return frozenset(((key, _hashable(value)) for key, value in x.items()))  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, T.AbstractSet):  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return frozenset(x)  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return x  #59 (line in Coconut source)





        if _coconut_match_check_1 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hashable', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




grouping: Group[T.Any] = Group(_hashable)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: hashing :: Hashable a => Group a
#: -- values with the same hash
hashing: Group[T.Any] = Group(hash)  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #71 (line in Coconut source)

def runGroup(g: Group[_coconut_typevar_A_1], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_1])]) -> T.List[T.List[_coconut_typevar_B_1]]:  #71 (line in Coconut source)
    """
    runGroup :: Group a -> [(a,b)] -> [[b]]
    -- the second elements for each different first one, in the order that
    --  they first appear in
    """  #76 (line in Coconut source)
    return list(_collected([(g.getKey(key), x) for key, x in xs]).values())  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGroup)  #71 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #80 (line in Coconut source)

def _collected(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_B_2])]) -> T.Dict[_coconut_typevar_K_0, T.List[_coconut_typevar_B_2]]:  #80 (line in Coconut source)
    found: T.Dict[_coconut_typevar_K_0, T.List[_coconut_typevar_B_2]] = {}  #81 (line in Coconut source)
    consume((found.setdefault(key, []).append(x) for key, x in xs))  # NOQA (local)  #82 (line in Coconut source)
    return found  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #80 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.List[T.List[_coconut_typevar_A_2]]:  #86 (line in Coconut source)
    """
    group :: Grouping a => [a] -> [[a]]
    -- unlike Data.List's, it finds all of the elements that are equal:
    --  group([1, 2, 1]) == [[1, 1], [2]]
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(groupWith)(ident, xs)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #86 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def groupWith(func: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[T.List[_coconut_typevar_A_3]]:  #95 (line in Coconut source)
    """groupWith :: Grouping b => (a -> b) -> [a] -> [[a]]"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(runGroup)(grouping, [(func(x), x) for x in xs])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupWith)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[_coconut_typevar_A_4]:  #100 (line in Coconut source)
    """nub :: Grouping a => [a] -> [a] -- the first of each"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(nubWith)(ident, xs)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #100 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #105 (line in Coconut source)

def nubWith(func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> T.List[_coconut_typevar_A_5]:  #105 (line in Coconut source)
    """nubWith :: Grouping b => (a -> b) -> [a] -> [a]"""  #106 (line in Coconut source)
    return [same[0] for same in groupWith(func, xs)]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubWith)  #105 (line in Coconut source)


def groupingEq(x: T.Any, y: T.Any) -> bool:  #110 (line in Coconut source)
    """groupingEq :: Grouping a => a -> a -> Bool"""  #111 (line in Coconut source)
    return grouping.getKey(x) == grouping.getKey(y)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupingEq)  #110 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "Group",  #116 (line in Coconut source)
    "grouping",  #117 (line in Coconut source)
    "nub",  #118 (line in Coconut source)
    "nubWith",  #119 (line in Coconut source)
    "group",  #120 (line in Coconut source)
    "groupWith",  #121 (line in Coconut source)
    "groupingEq",  #122 (line in Coconut source)
    "runGroup",  #123 (line in Coconut source)
    "hashing"]  #124 (line in Coconut source)
