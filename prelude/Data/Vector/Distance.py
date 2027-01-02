#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e8cbc18

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Vector/Distance.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Distance: the cheapest changes from one sequence to another, for any kinds of
changes and costs (the edit-distance-vector package).

    leastChanges(strParams, "kitten", "sitting") == (
        Sum(3), [("replace", 0, "s"), ("replace", 4, "i"), ("insert", 6, "g")]
    )

Each change's position counts the changes before it, so that they can be made in order.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import mappend  #14 (line in Coconut source)
from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.Data.Monoid import Sum  #15 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Params(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_V_0], bool]', '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]', '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]', '_coconut.typing.Callable[[int, _coconut_typevar_V_0, _coconut_typevar_V_0], _coconut_typevar_O_0]', '_coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_C_0]', '_coconut.typing.Callable[[_coconut_typevar_O_0], int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_O_0, _coconut_typevar_C_0]):  #18 (line in Coconut source)
        __match_args__ = ('equivalent', 'delete', 'insert', 'substitute', 'cost', 'positionOffset')  #18 (line in Coconut source)
        def __new__(cls,  #18 (line in Coconut source)
            equivalent: '_coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_V_0], bool]',  #19 (line in Coconut source)
            delete: '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]',  #20 (line in Coconut source)
            insert: '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]',  #21 (line in Coconut source)
            substitute: '_coconut.typing.Callable[[int, _coconut_typevar_V_0, _coconut_typevar_V_0], _coconut_typevar_O_0]',  #22 (line in Coconut source)
            cost: '_coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_C_0]',  #23 (line in Coconut source)
            positionOffset: '_coconut.typing.Callable[[_coconut_typevar_O_0], int]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def equivalent(self) -> '_coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_V_0], bool]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def delete(self) -> '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def insert(self) -> '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def substitute(self) -> '_coconut.typing.Callable[[int, _coconut_typevar_V_0, _coconut_typevar_V_0], _coconut_typevar_O_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def cost(self) -> '_coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_C_0]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def positionOffset(self) -> '_coconut.typing.Callable[[_coconut_typevar_O_0], int]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Params(_coconut.NamedTuple("Params", [("equivalent", '_coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_V_0], bool]'), ("delete", '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]'), ("insert", '_coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]'), ("substitute", '_coconut.typing.Callable[[int, _coconut_typevar_V_0, _coconut_typevar_V_0], _coconut_typevar_O_0]'), ("cost", '_coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_C_0]'), ("positionOffset", '_coconut.typing.Callable[[_coconut_typevar_O_0], int]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_O_0, _coconut_typevar_C_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Params(_coconut_data_fields_Params[_coconut_typevar_V_0, _coconut_typevar_O_0, _coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_O_0, _coconut_typevar_C_0]):  #18 (line in Coconut source)
    """
    data Params v o c = Params
      {equivalent :: v -> v -> Bool, delete, insert :: Int -> v -> o,
       substitute :: Int -> v -> v -> o, cost :: o -> c, positionOffset :: o -> Int}
    -- how to tell what's the same, what the changes are, what each of them costs (in a
    -- monoid that can be ordered), and how far each moves the position of the next
    """  #32 (line in Coconut source)


    #: -- the changes up to one place in both sequences: their cost, the position after them, and
    #: -- the changes themselves, last first (nested, so that the next place can share them)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('equivalent', 'delete', 'insert', 'substitute', 'cost', 'positionOffset')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        equivalent: _coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_V_0], bool]  #18 (line in Coconut source)
        delete: _coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]  #18 (line in Coconut source)
        insert: _coconut.typing.Callable[[int, _coconut_typevar_V_0], _coconut_typevar_O_0]  #18 (line in Coconut source)
        substitute: _coconut.typing.Callable[[int, _coconut_typevar_V_0, _coconut_typevar_V_0], _coconut_typevar_O_0]  #18 (line in Coconut source)
        cost: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_C_0]  #18 (line in Coconut source)
        positionOffset: _coconut.typing.Callable[[_coconut_typevar_O_0], int]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (equivalent, delete, insert, substitute, cost, positionOffset,) = _coconut.data_field_getters(6)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('equivalent', 'delete', 'insert', 'substitute', 'cost', 'positionOffset'))  #18 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    _Path = _coconut.TypeAliasType("_Path", '(_coconut.typing.Tuple[T.Any, int, T.Any])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _Path = _coconut_type_alias('_Path', '(_coconut.typing.Tuple[T.Any, int, T.Any])', _coconut.globals())  #37 (line in Coconut source)


_start: _Path = (mempty, 0, None)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


def _changed(params: Params[T.Any, T.Any, T.Any], change: T.Any, before: _Path) -> _Path:  #42 (line in Coconut source)
    cost, position, changes = before  #43 (line in Coconut source)
    return (  #44 (line in Coconut source)
        mappend(params.cost(change), cost),  #45 (line in Coconut source)
        position + params.positionOffset(change),  #46 (line in Coconut source)
        (change, changes))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #42 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _deleted(params: Params[T.Any, T.Any, T.Any], before: _Path, x: T.Any) -> _Path:  #51 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(params, params.delete(before[1], x), before)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deleted)  #51 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _inserted(params: Params[T.Any, T.Any, T.Any], before: _Path, y: T.Any) -> _Path:  #55 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(params, params.insert(before[1], y), before)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inserted)  #55 (line in Coconut source)


def _next_column(  #59 (line in Coconut source)
    params: Params[T.Any, T.Any, T.Any],  #60 (line in Coconut source)
    source: _coconut.typing.Sequence[T.Any],  #61 (line in Coconut source)
    column: T.List[_Path],  #62 (line in Coconut source)
    y: T.Any  #63 (line in Coconut source)
    ) -> T.List[_Path]:  #64 (line in Coconut source)
    """The paths to each place in the source and just after y, from those to just before it."""  #65 (line in Coconut source)
    @_coconut_match_params('2 above, _coconut_match_arg_1')  #66 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #66 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_match_set_name_above = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_match_set_name_diagonal = _coconut.unmatched  #69 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #69 (line in Coconut source)
            above = _coconut.unmatched  #69 (line in Coconut source)
            x = _coconut.unmatched  #69 (line in Coconut source)
            diagonal = _coconut.unmatched  #69 (line in Coconut source)
            left = _coconut.unmatched  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step(above, (x, diagonal, left))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_set_name_above = _coconut_match_args[0]  #69 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[1]  #69 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step(above, (x, diagonal, left))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #69 (line in Coconut source)
        _coconut_match_set_name_diagonal = _coconut_match_temp_0[1]  #69 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_0[2]  #69 (line in Coconut source)
        if _coconut_match_kwargs:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step(above, (x, diagonal, left))', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
        above = _coconut_match_set_name_above  #69 (line in Coconut source)
        x = _coconut_match_set_name_x  #69 (line in Coconut source)
        diagonal = _coconut_match_set_name_diagonal  #69 (line in Coconut source)
        left = _coconut_match_set_name_left  #69 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #69 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step(above, (x, diagonal, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)

        if params.equivalent(x, y):  #70 (line in Coconut source)
            return (diagonal[0], diagonal[1] + 1, diagonal[2])  #71 (line in Coconut source)
        replacement = params.substitute(diagonal[1], x, y)  #72 (line in Coconut source)
        return min(  #73 (line in Coconut source)
            _deleted(params, above, x),  #74 (line in Coconut source)
            _inserted(params, left, y),  #75 (line in Coconut source)
            _changed(params, replacement, diagonal),  #76 (line in Coconut source)
            key=_coconut.operator.itemgetter((0)))  #77 (line in Coconut source)


    if TYPE_CHECKING:  #69 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #69 (line in Coconut source)
        def _coconut_where_step_0(above: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #69 (line in Coconut source)


    return list(  #66 (line in Coconut source)
        scan(_coconut_where_step_0, zip(source, column, column[1:]), _inserted(params, column[0], y)))  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_column)  #59 (line in Coconut source)


def _finished(path: _Path) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #81 (line in Coconut source)
    return (path[0], list(unfold(lambda rest: rest and (rest[0], rest[1]), path[2]))[::-1])  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #81 (line in Coconut source)


def _columns(  #85 (line in Coconut source)
    params: Params[T.Any, T.Any, T.Any],  #86 (line in Coconut source)
    source: _coconut.typing.Sequence[T.Any],  #87 (line in Coconut source)
    destination: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Iterable[T.List[_Path]]:  #88 (line in Coconut source)
    return scan(_coconut_partial(  #90 (line in Coconut source)
        _next_column, params, source),  #91 (line in Coconut source)
        destination,  #92 (line in Coconut source)
        list(scan(_coconut_partial(_deleted, params), source, _start)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #85 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def leastChanges(  #97 (line in Coconut source)
    params: Params[_coconut_typevar_V_1, _coconut_typevar_O_1, _coconut_typevar_C_1],  #98 (line in Coconut source)
    source: _coconut.typing.Sequence[_coconut_typevar_V_1],  #99 (line in Coconut source)
    destination: _coconut.typing.Sequence[_coconut_typevar_V_1]) -> (  #100 (line in Coconut source)
    _coconut.typing.Tuple[_coconut_typevar_C_1, T.List[_coconut_typevar_O_1]]):  #101 (line in Coconut source)
    """
    leastChanges :: (Monoid c, Ord c) => Params v o c -> Vector v -> Vector v -> (c, [o])
    -- the changes that turn the source into the destination, and what they cost together
    -- (mempty if there are none)
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_finished)(_coconut_iter_getitem(_columns(params, source, destination), -1)[-1])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leastChanges)  #97 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #110 (line in Coconut source)

def allChanges(  #110 (line in Coconut source)
    params: Params[_coconut_typevar_V_2, _coconut_typevar_O_2, _coconut_typevar_C_2],  #111 (line in Coconut source)
    source: _coconut.typing.Sequence[_coconut_typevar_V_2],  #112 (line in Coconut source)
    destination: _coconut.typing.Sequence[_coconut_typevar_V_2]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_C_2, T.List[_coconut_typevar_O_2]])]:  #113 (line in Coconut source)
    """
    allChanges :: (Monoid c, Ord c) => Params v o c -> Vector v -> Vector v -> ChangeMatrix o c
    -- those from each start of the source to each start of the destination: all of the
    -- former for the empty destination, and so on
    """  #119 (line in Coconut source)
    return [  #120 (line in Coconut source)
        _finished(path)  #121 (line in Coconut source)
        for column in _columns(params, source, destination)  #122 (line in Coconut source)
        for path in column]  #123 (line in Coconut source)


#: strParams :: Params Char (String, Int, Char) (Sum Int)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(allChanges)  #110 (line in Coconut source)


strParams: Params[str, (_coconut.typing.Tuple[str, int, str]), Sum[int]] = Params(  #128 (line in Coconut source)
    equivalent=(_coconut.operator.eq),  #129 (line in Coconut source)
    delete=lambda i, c: ("delete", i, c),  #130 (line in Coconut source)
    insert=lambda i, c: ("insert", i, c),  #131 (line in Coconut source)
    substitute=lambda i, _, c: ("replace", i, c),  #132 (line in Coconut source)
    cost=const(Sum(1)),  #133 (line in Coconut source)
    positionOffset=lambda change: 0 if change[0] == "delete" else 1)  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


__all__ = ["Params", "leastChanges", "allChanges", "strParams"]  #138 (line in Coconut source)
