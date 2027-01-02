#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8748ed4a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Pipeline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Pipeline: statements that are sent together, without waiting for each
one's result before the next. They can't depend on each other, so a Pipeline
is an Applicative, and not a Monad:

    both: Pipeline[(int; str[])] = liftA2(
        (,), statement((1, 2), add), statement((), names)
    )

Outside of a transaction, they're one: if a statement fails, none of them
has done anything.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Hasql.Statement import Statement  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_type_first_Pipeline(_coconut.type_first['Pipeline']): pass  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
class _coconut_union_Pipeline(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    """
    data Pipeline a
    """  #22 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Pipeline[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Pipeline[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('_Pure', '_Send', '_Apply')  #19 (line in Coconut source)

    if TYPE_CHECKING:  #28 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[_Pure[_coconut_typevar_A_0], _Send[_coconut_typevar_A_0], _Apply[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Pipeline[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #28 (line in Coconut source)

            if _coconut.isinstance(self, _Pure):  #30 (line in Coconut source)
                x = self.x  #30 (line in Coconut source)
                return _Pure(func(x))  #30 (line in Coconut source)
            pipeline = self  #31 (line in Coconut source)
            return _Apply(_Pure(func), pipeline)  #31 (line in Coconut source)

    else:  #28 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #28 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #28 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #28 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
            if not _coconut_match_check_0:  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _Pure):  #30 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Pure, '_Pure', 1)  #30 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #30 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #30 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    x = _coconut_match_set_name_x  #30 (line in Coconut source)
                    func = _coconut_match_set_name_func  #30 (line in Coconut source)

                    return _Pure(func(x))  #30 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pipeline" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pipeline")  #31 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                    _coconut_match_set_name_pipeline = _coconut_match_temp_3  #31 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    pipeline = _coconut_match_set_name_pipeline  #31 (line in Coconut source)
                    func = _coconut_match_set_name_func  #31 (line in Coconut source)

                    return _Apply(_Pure(func), pipeline)  #31 (line in Coconut source)


            if _coconut_match_check_0 is False:  #28 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




    @staticmethod  #33 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Pipeline[_coconut_typevar_B_1]:  #34 (line in Coconut source)
        return _Pure(x)  #34 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Pure[_coconut_typevar_A_0], _Send[_coconut_typevar_A_0], _Apply[_coconut_typevar_A_0]], other: Pipeline[T.Any]) -> Pipeline[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
        return _Apply(self, other)  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Pipeline = _coconut.class_named(_coconut_py_str('Pipeline'))(_coconut_union_Pipeline)  #19 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_tuple__Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        pass  #23 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut_type_first_Pipeline, _coconut_data_tuple__Pure[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('x',)  #23 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class _Pure(_coconut_union_Pipeline[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('x',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        x: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_tuple__Send(_coconut.typing.Tuple['Statement[T.Any, _coconut_typevar_A_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
    class _coconut_data_fields__Send(_coconut_type_first_Pipeline, _coconut_data_tuple__Send[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('stmt', 'params')  #24 (line in Coconut source)
        def __new__(cls, stmt: 'Statement[T.Any, _coconut_typevar_A_0]', params: 'T.Any'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def stmt(self) -> 'Statement[T.Any, _coconut_typevar_A_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def params(self) -> 'T.Any':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields__Send(_coconut.NamedTuple("_Send", [("stmt", 'Statement[T.Any, _coconut_typevar_A_0]'), ("params", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class _Send(_coconut_union_Pipeline[_coconut_typevar_A_0], _coconut_data_fields__Send[_coconut_typevar_A_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('stmt', 'params')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        stmt: Statement[T.Any, _coconut_typevar_A_0]  #24 (line in Coconut source)
        params: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stmt, params,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stmt', 'params'))  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_tuple__Apply(_coconut.typing.Tuple[_coconut.typing.Union['Pipeline[T.Any]', '_coconut_never_type_Pipeline'], 'Pipeline[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
    class _coconut_data_fields__Apply(_coconut_type_first_Pipeline, _coconut_data_tuple__Apply[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #25 (line in Coconut source)
        def __new__(cls, func: 'Pipeline[T.Any]', arg: 'Pipeline[T.Any]') -> '_Apply[_coconut.typing.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def func(self) -> 'Pipeline[T.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def arg(self) -> 'Pipeline[T.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields__Apply(_coconut.NamedTuple("_Apply", [("func", 'Pipeline[T.Any]'), ("arg", 'Pipeline[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class _Apply(_coconut_union_Pipeline[_coconut_typevar_A_0], _coconut_data_fields__Apply[_coconut_typevar_A_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        func: Pipeline[T.Any]  #25 (line in Coconut source)
        arg: Pipeline[T.Any]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #25 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    _coconut_never_type_Pipeline: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Pure[_coconut.typing.Any], _coconut_data_tuple__Send[_coconut.typing.Any], _coconut_data_tuple__Apply[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #19 (line in Coconut source)
    Pipeline: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Pipeline, _Pure[_coconut_typevar_A_0], _Send[_coconut_typevar_A_0], _Apply[_coconut_typevar_A_0]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Pipeline.__union_variants__ = (_Pure, _Send, _Apply)  #19 (line in Coconut source)
    _coconut_union_Pipeline.__union__ = _coconut_union_Pipeline  #19 (line in Coconut source)
    Pipeline = _coconut_union_Pipeline  #19 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #39 (line in Coconut source)

def statement(params: _coconut_typevar_P_0, stmt: Statement[_coconut_typevar_P_0, _coconut_typevar_R_0]) -> Pipeline[_coconut_typevar_R_0]:  #39 (line in Coconut source)
    """
    statement :: params -> Statement params result -> Pipeline result
    """  #42 (line in Coconut source)
    return _Send(stmt, params)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statement)  #39 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _flattened(left: T.Any, parts: T.List[_coconut.typing.Optional[Pipeline[T.Any]]]) -> T.List[_coconut.typing.Optional[Pipeline[T.Any]]]:  #46 (line in Coconut source)
        """
    Its parts in the order of a calculator's, where each _Apply (here, None)
    comes after its function and argument; from the last to the first. What's
    left to do is a pair of the next one and the rest, or ().
    """  #46 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #46 (line in Coconut source)
            if _coconut.isinstance(left, _coconut.tuple) and _coconut.len(left) == 0 or _coconut.isinstance(left, _coconut.tuple) and _coconut.len(left) == 2:  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(left, left if not _coconut.isinstance(left, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #46 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #56 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and not _coconut.isinstance(left, (_coconut.str, _coconut.bytes)) and _coconut.len(left) == 0:  #56 (line in Coconut source)
            return parts  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #57 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and not _coconut.isinstance(left, (_coconut.str, _coconut.bytes)) and _coconut.len(left) == 2 and _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_item_0 = left[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Apply)  #57 (line in Coconut source)
            func = _coconut_case_item_0.func  #57 (line in Coconut source)
            arg = _coconut_case_item_0.arg  #57 (line in Coconut source)
            _coconut_case_left_0 = left[1]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            parts.append(None)  # NOQA (a list of its own)  #58 (line in Coconut source)
            return _flattened((arg, (func, _coconut_case_left_0)), parts)  #59 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #60 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and not _coconut.isinstance(left, (_coconut.str, _coconut.bytes)) and _coconut.len(left) == 2:  #60 (line in Coconut source)
            part = _coconut_sentinel  #60 (line in Coconut source)
            _coconut_case_left_1 = left[1]  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
            parts.append(part)  # NOQA (a list of its own)  #61 (line in Coconut source)
            return _flattened(_coconut_case_left_1, parts)  #62 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('1 left, parts', {"left": 'T.Any', "parts": 'T.List[_coconut.typing.Optional[Pipeline[T.Any]]]', "return": 'T.List[_coconut.typing.Optional[Pipeline[T.Any]]]'})  #46 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """
    Its parts in the order of a calculator's, where each _Apply (here, None)
    comes after its function and argument; from the last to the first. What's
    left to do is a pair of the next one and the rest, or ().
    """  #46 (line in Coconut source)
        while True:  #46 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_1:  #56 (line in Coconut source)
                if not TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #56 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #56 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #56 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #56 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #56 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_6  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_1 = True  #56 (line in Coconut source)
                    if _coconut_match_check_1:  #56 (line in Coconut source)
                        parts = _coconut_match_set_name_parts  #56 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #56 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), parts)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                        return parts  #56 (line in Coconut source)

            if not _coconut_match_check_1:  #57 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #57 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #57 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #57 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #57 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_7[1]  #57 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_8  #57 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, _Apply):  #57 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Apply and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Apply, '_Apply', 2)  #57 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #57 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_10[0]  #57 (line in Coconut source)
                                    _coconut_match_set_name_arg = _coconut_match_temp_10[1]  #57 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                        _coconut_match_check_1 = True  #57 (line in Coconut source)
                    if _coconut_match_check_1:  #57 (line in Coconut source)
                        func = _coconut_match_set_name_func  #57 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #57 (line in Coconut source)
                        left = _coconut_match_set_name_left  #57 (line in Coconut source)
                        parts = _coconut_match_set_name_parts  #57 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #57 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Apply(func, arg), left), parts)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                        parts.append(None)  # NOQA (a list of its own)  #58 (line in Coconut source)
                        try:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = _flattened is _coconut_recursive_func_0  #59 (line in Coconut source)
                        except _coconut.NameError:  #59 (line in Coconut source)
                            _coconut_tre_check_0 = False  #59 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = ((arg, (func, left)), parts,), {}  #59 (line in Coconut source)
                            continue  #59 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            return _coconut_tail_call_of(_flattened)((arg, (func, left)), parts)  #59 (line in Coconut source)


            if not _coconut_match_check_1:  #60 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #60 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #60 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #60 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #60 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_11[0]  #60 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_11[1]  #60 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_12  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                    if _coconut_match_check_1:  #60 (line in Coconut source)
                        part = _coconut_match_set_name_part  #60 (line in Coconut source)
                        left = _coconut_match_set_name_left  #60 (line in Coconut source)
                        parts = _coconut_match_set_name_parts  #60 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #60 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((part, left), parts)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)

                        parts.append(part)  # NOQA (a list of its own)  #61 (line in Coconut source)
                        try:  #62 (line in Coconut source)
                            _coconut_tre_check_0 = _flattened is _coconut_recursive_func_0  #62 (line in Coconut source)
                        except _coconut.NameError:  #62 (line in Coconut source)
                            _coconut_tre_check_0 = False  #62 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #62 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (left, parts,), {}  #62 (line in Coconut source)
                            continue  #62 (line in Coconut source)
                        else:  #62 (line in Coconut source)
                            return _coconut_tail_call_of(_flattened)(left, parts)  #62 (line in Coconut source)




            if _coconut_match_check_1 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _flattened', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
            return None  #46 (line in Coconut source)

    _coconut_recursive_func_0 = _flattened  #46 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

def run(  #65 (line in Coconut source)
    pipeline: Pipeline[_coconut_typevar_A_1],  #66 (line in Coconut source)
    send: _coconut.typing.Callable[[_coconut.typing.Sequence[(_coconut.typing.Tuple[Statement[T.Any, T.Any], T.Any])]], T.List[T.Any]]) -> _coconut_typevar_A_1:  #67 (line in Coconut source)
    """What a pipeline gives, with a function that sends all of its statements."""  #69 (line in Coconut source)
    parts = _flattened((pipeline, ()), [])[::-1]  #70 (line in Coconut source)
    sent = [(part.stmt, part.params) for part in parts if (_coconut.isinstance)(part, _Send)]  #71 (line in Coconut source)
    results = iter(send(sent) if sent else [])  #72 (line in Coconut source)
    return reduce(_coconut_complex_partial(_step, {2: results}, 3, ()), parts, ())[0]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #65 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    def _step(stack: T.Any, part: _coconut.typing.Optional[Pipeline[T.Any]], results: T.Iterator[T.Any]) -> T.Any:  #76 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #78 (line in Coconut source)
        _coconut_case_item_1 = stack  #78 (line in Coconut source)
        _coconut_case_item_2 = part  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #78 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #78 (line in Coconut source)
            assert _coconut_case_item_2 is None  #78 (line in Coconut source)
            arg = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            func = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            rest = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            return (func(arg), rest)  #78 (line in Coconut source)
        if _coconut.isinstance(part, _Pure):  #79 (line in Coconut source)
            x = part.x  #79 (line in Coconut source)
            return (x, stack)  #79 (line in Coconut source)
        return (next(results), stack)  #80 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_match_params('2 stack, part, results', {"stack": 'T.Any', "part": '_coconut.typing.Optional[Pipeline[T.Any]]', "results": 'T.Iterator[T.Any]', "return": 'T.Any'})  #76 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if _coconut_match_args_len == 3:  #78 (line in Coconut source)
                if _coconut_match_args[1] is None:  #78 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #78 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_13[0]  #78 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[1]  #78 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #78 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_14[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #78 (line in Coconut source)
                func = _coconut_match_set_name_func  #78 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #78 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #78 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((arg, (func, rest)), None, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)

                return (func(arg), rest)  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stack" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Pure):  #79 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Pure and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, _Pure, '_Pure', 1)  #79 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                return (x, stack)  #79 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("stack" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("results" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("results")  #80 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_17  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_match_check_2:  #80 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #80 (line in Coconut source)
                results = _coconut_match_set_name_results  #80 (line in Coconut source)

                return (next(results), stack)  #80 (line in Coconut source)



        if _coconut_match_check_2 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




__all__ = ["Pipeline", "statement"]  #83 (line in Coconut source)
