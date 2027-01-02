#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8de35935

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Apecs/Experimental/Stores.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Experimental.Stores: components with a history.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Apecs.Components import MaybeStore  #7 (line in Coconut source)
from prelude.Apecs.Components import storeOf  #7 (line in Coconut source)
from prelude.Apecs.Core import Store  #8 (line in Coconut source)
from prelude.Apecs.Core import World  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #12 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    class _coconut_data_fields_Stack(_coconut.typing.Tuple['T.List[_coconut_typevar_C_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #12 (line in Coconut source)
        __match_args__ = ('getStack',)  #12 (line in Coconut source)
        def __new__(cls, getStack: 'T.List[_coconut_typevar_C_0]'):  #12 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def getStack(self) -> 'T.List[_coconut_typevar_C_0]':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    class _coconut_data_fields_Stack(_coconut.NamedTuple("Stack", [("getStack", 'T.List[_coconut_typevar_C_0]')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #12 (line in Coconut source)
        __slots__ = ()  #12 (line in Coconut source)
class Stack(_coconut_data_fields_Stack[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #12 (line in Coconut source)
    """
    newtype Stack c = Stack {getStack :: [c]}
    -- all that a component whose store is a Pushdown has been, newest first:
    --  get(Stack[Mode], ety)
    """  #17 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('getStack',)  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        getStack: T.List[_coconut_typevar_C_0]  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getStack,) = _coconut.data_field_getters(1)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    @staticmethod  #19 (line in Coconut source)
    def __getStore__(world: World, tp: T.Any) -> Store:  #20 (line in Coconut source)
        return StackStore(_pushdown(storeOf(world, tp)))  #21 (line in Coconut source)


    def __explWrite__(self, world: World, ety: int) -> None:  #23 (line in Coconut source)
        if not self.getStack:  #24 (line in Coconut source)
            raise TypeError(  #25 (line in Coconut source)
                "Stack([]) doesn't say of what: write Not(Stack[Component]) instead")  #26 (line in Coconut source)
        newest: T.Any = self.getStack[0]  #28 (line in Coconut source)
        _pushdown(storeOf(world, newest.__component__)).stacks.__explSet__(ety, self)  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getStack',))  #29 (line in Coconut source)

def _pushdown(store: T.Any) -> Pushdown:  #32 (line in Coconut source)
    if not (_coconut.isinstance)(store, Pushdown):  #33 (line in Coconut source)
        raise TypeError(f"{store.shown()} has no history: only a Pushdown does")  #34 (line in Coconut source)
    return store  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushdown)  #32 (line in Coconut source)


class Pushdown(Store):  #38 (line in Coconut source)
    """
    newtype Pushdown s c = Pushdown (s (Stack c))
    -- setting a component puts it on top of what was there, and destroying
    --  it brings that back: @component(Pushdown$(Map))
    """  #43 (line in Coconut source)

    def __init__(self, inner: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any) -> None:  #45 (line in Coconut source)
        self.stacks = inner(tp)  #46 (line in Coconut source)


    def shown(self) -> str:  #48 (line in Coconut source)
        return f"a Pushdown of {self.stacks.shown()}"  #48 (line in Coconut source)


    def _stack(self, ety: int) -> T.List[T.Any]:  #50 (line in Coconut source)
        _coconut_case_match_to_0 = MaybeStore(self.stacks).__explGet__(ety)  #51 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_set_name_stack = _coconut.unmatched  #52 (line in Coconut source)
            stack = _coconut.unmatched  #52 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #52 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #52 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_temp_0[0]  #52 (line in Coconut source)
                _coconut_case_match_check_0 = True  #52 (line in Coconut source)
        if _coconut_case_match_check_0:  #52 (line in Coconut source)
            stack = _coconut_match_set_name_stack  #52 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            return stack.getStack  #52 (line in Coconut source)
        return []  #53 (line in Coconut source)


    def __explGet__(self, ety: int) -> T.Any:  #55 (line in Coconut source)
        return self.stacks.__explGet__(ety).getStack[0]  #55 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #57 (line in Coconut source)
        return self._stack(ety) != []  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __explSet__(self, ety: int, x: T.Any) -> None:  #59 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explSet__)(ety, Stack([x, *self._stack(ety)]))  #60 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #62 (line in Coconut source)
        _coconut_case_match_to_1 = self._stack(ety)  #63 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #64 (line in Coconut source)
            _coconut_match_set_name_older = _coconut.unmatched  #64 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #64 (line in Coconut source)
            older = _coconut.unmatched  #64 (line in Coconut source)
            rest = _coconut.unmatched  #64 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #64 (line in Coconut source)
            _coconut_match_set_name_older = _coconut_case_match_to_1[1]  #64 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.list(_coconut_case_match_to_1)[2:]  #64 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_1  #64 (line in Coconut source)
            _coconut_case_match_check_1 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_1:  #64 (line in Coconut source)
            older = _coconut_match_set_name_older  #64 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #64 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #64 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_, older] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #64 (line in Coconut source)
            self.stacks.__explSet__(ety, Stack([older, *rest]))  #65 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #66 (line in Coconut source)
            self.stacks.__explDestroy__(ety)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explMembers__)()  #69 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #69 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

class StackStore(Store):  #72 (line in Coconut source)
    """newtype StackStore s = StackStore s"""  #73 (line in Coconut source)

    def __init__(self, pushdown: Pushdown) -> None:  #75 (line in Coconut source)
        self.stacks = pushdown.stacks  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explGet__)(ety)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #80 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explExists__)(ety)  #80 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #82 (line in Coconut source)
        if x.getStack:  #83 (line in Coconut source)
            self.stacks.__explSet__(ety, x)  #84 (line in Coconut source)
        else:  #85 (line in Coconut source)
            self.stacks.__explDestroy__(ety)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __explDestroy__(self, ety: int) -> None:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explDestroy__)(ety)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self.stacks.__explMembers__)()  #90 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #90 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #90 (line in Coconut source)

__all__ = ["Pushdown", "Stack"]  #93 (line in Coconut source)
