#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ddbcc06

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.Tree: rose trees of a value and the smaller ones that it
shrinks to, which are only worked out when they're looked at.

A Tree is a function that gives its Node, or None for a value that was
discarded. If working it out takes effects (as it does for a property's, whose
test has to be run again), it gives those instead, as an Effect.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.Hedgehog.Internal.Shrink import halves  #14 (line in Coconut source)


class Effect(_coconut.collections.namedtuple("Effect", ('action',))):  #17 (line in Coconut source)
    """An action that gives a Node or None."""  #18 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('action',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

def _no_children() -> _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]:  #21 (line in Coconut source)
    return ()  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_children)  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('value', 'children', 'journal')  #24 (line in Coconut source)
        def __new__(cls,  #24 (line in Coconut source)
            value: '_coconut_typevar_A_0',  #25 (line in Coconut source)
            children: '_coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]',  #26 (line in Coconut source)
            journal: 'T.Any'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def children(self) -> '_coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def journal(self) -> 'T.Any':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("value", '_coconut_typevar_A_0'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]'), ("journal", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Node(_coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data NodeT m a = NodeT {nodeValue :: a, nodeChildren :: [TreeT m a]}
    -- children() gives the shrinks, best first; journal is what a test
    --  logged (newest first, as nested pairs)
    """  #33 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('value', 'children', 'journal')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        value: _coconut_typevar_A_0  #24 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]  #24 (line in Coconut source)
        journal: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, children, journal,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    def __new__(cls,  #24 (line in Coconut source)
        value: _coconut_typevar_A_0,  #25 (line in Coconut source)
        children: _coconut.typing.Callable[[], _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.Any])]]=_no_children,  #26 (line in Coconut source)
        journal: T.Any=None):  #27 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (value, children, journal))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #24 (line in Coconut source)
        _field_defaults = {"children": __new__.__defaults__[0], "journal": __new__.__defaults__[1]}  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'children', 'journal'))  #24 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    Step = _coconut.TypeAliasType("Step", '_coconut.typing.Union[_coconut.typing.Optional[Node[_coconut_typevar_A_1]], Effect]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Step = _coconut_type_alias('Step', '_coconut.typing.Union[_coconut.typing.Optional[Node[_coconut_typevar_A_1]], Effect]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #36 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Tree = _coconut.TypeAliasType("Tree", '_coconut.typing.Callable[[], Step[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Tree = _coconut_type_alias('Tree', '_coconut.typing.Callable[[], Step[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #37 (line in Coconut source)



@_coconut_tco  #40 (line in Coconut source)
def lower(step: Step[T.Any]) -> T.Any:  #40 (line in Coconut source)
    """The step as an action."""  #41 (line in Coconut source)
    if (isinstance)(step, Effect):  #42 (line in Coconut source)
        return step.action  #42 (line in Coconut source)
    return _coconut_tail_call_of(pure)(step)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lower)  #40 (line in Coconut source)


def flatmap(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #45 (line in Coconut source)
    return flatten(map(func, xs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatmap)  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def then(step: Step[T.Any], func: _coconut.typing.Callable[[Node[T.Any]], Step[T.Any]]) -> Step[T.Any]:  #48 (line in Coconut source)
        """What func gives for the step's node, if it has one."""  #48 (line in Coconut source)

        if step is None:  #51 (line in Coconut source)
            return None  #51 (line in Coconut source)
        if _coconut.isinstance(step, Effect):  #52 (line in Coconut source)
            action = step.action  #52 (line in Coconut source)
            return Effect((bind)(action, (lambda step: lower(then(step, func)))))  #52 (line in Coconut source)
        node = step  #53 (line in Coconut source)
        return func(node)  #53 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('1 step, func', {"step": 'Step[T.Any]', "func": '_coconut.typing.Callable[[Node[T.Any]], Step[T.Any]]', "return": 'Step[T.Any]'})  #48 (line in Coconut source)
    def then(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """What func gives for the step's node, if it has one."""  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                if _coconut_match_args[0] is None:  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)

                return None  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Effect):  #52 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Effect and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Effect, 'Effect', 1)  #52 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #52 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_2[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                action = _coconut_match_set_name_action  #52 (line in Coconut source)
                func = _coconut_match_set_name_func  #52 (line in Coconut source)

                return Effect((bind)(action, (lambda step: lower(then(step, func)))))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_3  #53 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                node = _coconut_match_set_name_node  #53 (line in Coconut source)
                func = _coconut_match_set_name_func  #53 (line in Coconut source)

                return _coconut_tail_call_of(func)(node)  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def then', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




def then_in(func: _coconut.typing.Callable[[Node[T.Any]], Step[T.Any]], tree: Tree[T.Any]) -> Tree[T.Any]:  #56 (line in Coconut source)
    """The tree with its root changed by func."""  #57 (line in Coconut source)
    return lambda: then(tree(), func)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(then_in)  #56 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #61 (line in Coconut source)

def unfoldTree(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut.typing.Iterable[_coconut_typevar_A_3]], x: _coconut_typevar_A_3) -> Node[_coconut_typevar_A_3]:  #61 (line in Coconut source)
    """
    unfold :: Monad m => (a -> [a]) -> a -> TreeT m a
    """  #64 (line in Coconut source)
    return Node(x, lambda: unfoldForest(func, x))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTree)  #61 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #68 (line in Coconut source)

def unfoldForest(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut.typing.Iterable[_coconut_typevar_A_4]], x: _coconut_typevar_A_4) -> _coconut.typing.Iterable[Tree[_coconut_typevar_A_4]]:  #68 (line in Coconut source)
    """
    unfoldForest :: Monad m => (a -> [a]) -> a -> [TreeT m a]
    """  #71 (line in Coconut source)
    return map(lambda y: _coconut_partial(unfoldTree, func, y), func(x))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldForest)  #68 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #75 (line in Coconut source)

def expand(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Iterable[_coconut_typevar_A_5]], node: Node[_coconut_typevar_A_5]) -> Node[_coconut_typevar_A_5]:  #75 (line in Coconut source)
    """
    expand :: Monad m => (a -> [a]) -> TreeT m a -> TreeT m a
    -- adds more shrinks to every node, after its own
    """  #79 (line in Coconut source)
    return Node(  #80 (line in Coconut source)
        node.value, lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #81 (line in Coconut source)
        (lambda: map(_coconut_partial(then_in, _coconut_partial(expand, func)), node.children()), lambda: unfoldForest(  #82 (line in Coconut source)
            func, node.value)))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #75 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #88 (line in Coconut source)

def prune(n: int, node: Node[_coconut_typevar_A_6]) -> Node[_coconut_typevar_A_6]:  #88 (line in Coconut source)
    """
    prune :: Monad m => Int -> TreeT m a -> TreeT m a
    -- keeps only n levels of shrinks
    """  #92 (line in Coconut source)
    return (  #93 (line in Coconut source)
        Node(node.value)  #94 (line in Coconut source)
        if n <= 0  #95 (line in Coconut source)
        else Node(node.value, lambda: map(_coconut_partial(then_in, _coconut_partial(prune, n - 1)), node.children())))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune)  #88 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #100 (line in Coconut source)

def mapNode(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_0], node: Node[_coconut_typevar_A_7]) -> Node[_coconut_typevar_B_0]:  #100 (line in Coconut source)
    """fmap, for a node."""  #101 (line in Coconut source)
    return Node(func(node.value), lambda: map(_coconut_partial(then_in, _coconut_partial(mapNode, func)), node.children()))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNode)  #100 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def deferred(tree: Tree[T.Any]) -> T.Any:  #105 (line in Coconut source)
    """The tree's root as an action, which doesn't start (or raise an exception) until it's run."""  #106 (line in Coconut source)
    return _coconut_tail_call_of((bind))(pure(()), (lambda _: lower(tree())))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deferred)  #105 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def hoistStep(nat: _coconut.typing.Callable[[T.Any], T.Any], step: Step[T.Any]) -> Step[T.Any]:  #110 (line in Coconut source)
    """hoist, for the trees below a root whose own effects have been run."""  #111 (line in Coconut source)
    return _coconut_tail_call_of(then)(  #112 (line in Coconut source)
        step, lambda node: node._replace(children=lambda: map(_coconut_partial(hoistTree, nat), node.children())))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistStep)  #110 (line in Coconut source)


def hoistTree(nat: _coconut.typing.Callable[[T.Any], T.Any], tree: Tree[T.Any]) -> Tree[T.Any]:  #117 (line in Coconut source)
    """hoist: runs all of the tree's effects with nat."""  #118 (line in Coconut source)
    return lambda: hoistStep(nat, Effect(nat(deferred(tree))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistTree)  #117 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #122 (line in Coconut source)

def consChild(x: _coconut_typevar_A_8, node: Node[_coconut_typevar_A_8]) -> Node[_coconut_typevar_A_8]:  #122 (line in Coconut source)
    """
    consChild :: Monad m => a -> TreeT m a -> TreeT m a
    """  #125 (line in Coconut source)
    return Node(node.value, lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [lambda: Node(x),], lambda: node.children()))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consChild)  #122 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #129 (line in Coconut source)

def mapMaybe(pred: _coconut.typing.Callable[[_coconut_typevar_A_9], Maybe[_coconut_typevar_B_1]], node: Node[_coconut_typevar_A_9]) -> _coconut.typing.Optional[Node[_coconut_typevar_B_1]]:  #129 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Tree a -> Maybe (Tree b)
    -- a shrink that pred gives Nothing for is replaced by its own shrinks
    """  #133 (line in Coconut source)
    _coconut_where_y_0 = pred(node.value)  #139 (line in Coconut source)


    return (  #134 (line in Coconut source)
        Node(_coconut_where_y_0.x, lambda: flatmap(_coconut_partial(_kept, pred), node.children()))  #135 (line in Coconut source)
        if (isinstance)(_coconut_where_y_0, Just)  #136 (line in Coconut source)
        else None)  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #129 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _kept(  #142 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #143 (line in Coconut source)
    tree: Tree[T.Any]) -> _coconut.typing.Iterable[Tree[T.Any]]:  #144 (line in Coconut source)
    return _coconut_tail_call_of(_kept_step)(pred, tree())  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #142 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _kept_step(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], step: Step[T.Any]) -> _coconut.typing.Iterable[Tree[T.Any]]:  #148 (line in Coconut source)

        if step is None:  #150 (line in Coconut source)
            return ()  #150 (line in Coconut source)
        # (whether there's something to replace isn't known until it's run)
        if _coconut.isinstance(step, Effect):  #152 (line in Coconut source)
            _coconut_case_step_0 = step  #152 (line in Coconut source)
            return [lambda: then(_coconut_case_step_0, _coconut_partial(mapMaybe, pred)),]  #152 (line in Coconut source)
        node = step  #153 (line in Coconut source)
        _coconut_where_kept_0 = mapMaybe(pred, node)  #156 (line in Coconut source)


        return (  #153 (line in Coconut source)
            flatmap(_coconut_partial(_kept, pred), node.children()) if _coconut_where_kept_0 is None else [lambda: _coconut_where_kept_0,])  #154 (line in Coconut source)

else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 pred, step', {"pred": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "step": 'Step[T.Any]', "return": '_coconut.typing.Iterable[Tree[T.Any]]'})  #148 (line in Coconut source)
    def _kept_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #150 (line in Coconut source)
            if _coconut_match_args_len == 2:  #150 (line in Coconut source)
                if _coconut_match_args[1] is None:  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)

                return ()  #150 (line in Coconut source)


        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #152 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Effect):  #152 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_5  #152 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_6  #152 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Effect and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Effect, 'Effect', 1)  #152 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #152 (line in Coconut source)
                step = _coconut_match_set_name_step  #152 (line in Coconut source)

                return [lambda: then(step, _coconut_partial(mapMaybe, pred)),]  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("node" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #153 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("node")  #153 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_8  #153 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_9  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #153 (line in Coconut source)
                node = _coconut_match_set_name_node  #153 (line in Coconut source)

                _coconut_where_kept_0 = mapMaybe(pred, node)  #156 (line in Coconut source)


                if _coconut_where_kept_0 is None:  #154 (line in Coconut source)
                    return _coconut_tail_call_of(flatmap)(_coconut_partial(_kept, pred), node.children())  #154 (line in Coconut source)
                return [lambda: _coconut_where_kept_0,]  #154 (line in Coconut source)


        if _coconut_match_check_1 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kept_step', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #159 (line in Coconut source)

def interleave(nodes: _coconut.typing.Sequence[Node[_coconut_typevar_A_10]]) -> Node[T.List[_coconut_typevar_A_10]]:  #159 (line in Coconut source)
    """
    interleave :: Monad m => [NodeT m a] -> NodeT m [a]
    -- shrinks a list by leaving out some of its elements, and then by
    --  shrinking one of them
    """  #164 (line in Coconut source)
    return Node([node.value for node in nodes], lambda: (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #165 (line in Coconut source)
        (lambda: flatmap(_coconut_partial(_dropped, nodes), halves(len(nodes))),  #166 (line in Coconut source)
        lambda: flatmap(_coconut_partial(_shrunk_at, nodes), range(len(nodes))))))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #159 (line in Coconut source)


def _dropped(nodes: _coconut.typing.Sequence[Node[T.Any]], k: int) -> _coconut.typing.Iterable[Tree[T.Any]]:  #171 (line in Coconut source)
    """The lists without each k nodes in a row (or as many as are left at the end)."""  #172 (line in Coconut source)
    return map(lambda i: _coconut_partial(interleave, [*nodes[:i], *nodes[i + k:]]), range(0, len(nodes), k))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dropped)  #171 (line in Coconut source)


def _shrunk_at(nodes: _coconut.typing.Sequence[Node[T.Any]], i: int) -> _coconut.typing.Iterable[Tree[T.Any]]:  #176 (line in Coconut source)
    return map(  #177 (line in Coconut source)
        _coconut_lambda_partial(then_in, lambda node: interleave([*nodes[:i], node, *nodes[i + 1:]])),  #178 (line in Coconut source)
        nodes[i].children())  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrunk_at)  #176 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #183 (line in Coconut source)

def zipNodes(func: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_11]], T.Any], nodes: _coconut.typing.Sequence[Node[_coconut_typevar_A_11]]) -> Node[T.Any]:  #183 (line in Coconut source)
    """func of the nodes' values, which shrinks each of them in turn."""  #184 (line in Coconut source)
    return Node(func([node.value for node in nodes]), lambda: flatmap(lambda i: map(  #185 (line in Coconut source)
        _coconut_lambda_partial(then_in, lambda node: zipNodes(func, [*nodes[:i], node, *nodes[i + 1:]])),  #186 (line in Coconut source)
        nodes[i].children())  #187 (line in Coconut source)
        , range(len(nodes))))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipNodes)  #183 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #191 (line in Coconut source)

def forced(node: Node[_coconut_typevar_A_12]) -> _coconut.typing.Iterable[Node[_coconut_typevar_A_12]]:  #191 (line in Coconut source)
    """The shrinks of a node that aren't discarded, for a tree without effects."""  #192 (line in Coconut source)
    return (child for child in (tree() for tree in node.children()) if (isinstance)(child, Node))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forced)  #191 (line in Coconut source)


def depth(node: Node[T.Any]) -> int:  #196 (line in Coconut source)
    """
    depth :: Tree a -> Int
    """  #199 (line in Coconut source)
    return 1 + max(map(depth, forced(node)), default=0)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(depth)  #196 (line in Coconut source)


def render(node: Node[str]) -> str:  #203 (line in Coconut source)
    """
    render :: Tree String -> String
    """  #206 (line in Coconut source)
    return "\n".join(_lines(node)) + "\n"  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #203 (line in Coconut source)


def _lines(node: Node[str]) -> T.List[str]:  #210 (line in Coconut source)
    _coconut_where_shrinks_0 = list(forced(node))  #214 (line in Coconut source)
    _coconut_where_last_0 = len(_coconut_where_shrinks_0) - 1  #215 (line in Coconut source)


    return _root_lines(node.value) + [  #211 (line in Coconut source)
        line for i, child in enumerate(_coconut_where_shrinks_0) for line in _hung(i == _coconut_where_last_0, child)]  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _root_lines(s: str) -> T.List[str]:  #218 (line in Coconut source)
    if len(s) == 1:  #218 (line in Coconut source)
        return [" " + s,]  #218 (line in Coconut source)
    return _coconut_tail_call_of(s.split)("\n")  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root_lines)  #218 (line in Coconut source)


def _hung(is_last: bool, node: Node[str]) -> T.List[str]:  #221 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_other_0 = (" └╼", "   ") if is_last else (" ├╼", " │ ")  #223 (line in Coconut source)


    return [(_coconut_where_first_0 if i == 0 else _coconut_where_other_0) + line for i, line in enumerate(_lines(node))]  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hung)  #221 (line in Coconut source)


__all__ = [  #226 (line in Coconut source)
    "Effect",  #227 (line in Coconut source)
    "Node",  #228 (line in Coconut source)
    "Step",  #229 (line in Coconut source)
    "Tree",  #230 (line in Coconut source)
    "flatmap",  #231 (line in Coconut source)
    "lower",  #232 (line in Coconut source)
    "then",  #233 (line in Coconut source)
    "then_in",  #234 (line in Coconut source)
    "unfoldTree",  #235 (line in Coconut source)
    "unfoldForest",  #236 (line in Coconut source)
    "expand",  #237 (line in Coconut source)
    "prune",  #238 (line in Coconut source)
    "mapNode",  #239 (line in Coconut source)
    "deferred",  #240 (line in Coconut source)
    "hoistStep",  #241 (line in Coconut source)
    "hoistTree",  #242 (line in Coconut source)
    "consChild",  #243 (line in Coconut source)
    "mapMaybe",  #244 (line in Coconut source)
    "interleave",  #245 (line in Coconut source)
    "zipNodes",  #246 (line in Coconut source)
    "forced",  #247 (line in Coconut source)
    "depth",  #248 (line in Coconut source)
    "render"]  #249 (line in Coconut source)
