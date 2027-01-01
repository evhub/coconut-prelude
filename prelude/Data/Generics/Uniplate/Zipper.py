#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c26ad33

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Generics/Uniplate/Zipper.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Generics.Uniplate.Zipper: moving around in a value, one part at a time.

    z = zipper(Add(Var("x"), Neg(Var("y"))))
    (
        down(z)                                    # at Var("x")
        |> .__bind__(right)                        # at Neg(Var("y"))
        |> .__bind__(down)                         # at Var("y")
        |> fmap$(replaceHole$(Var("z")) ..> fromZipper)
    ) == Just(Add(Var("x"), Neg(Var("z"))))

(or, in a do block, z1 = await down(z), and so on). The parts are those that
Data.Generics.Uniplate finds, and a zipper from zipperBi goes between all of
the outermost values of a type.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.Generics.Uniplate import biplate  #20 (line in Coconut source)
from prelude.Data.Generics.Uniplate import uniplate  #20 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields__Level(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_A_0]', '_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_S_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('before', 'focus', 'after', 'rebuild')  #23 (line in Coconut source)
        def __new__(cls, before: '_coconut.typing.Sequence[_coconut_typevar_A_0]', focus: '_coconut_typevar_A_0', after: '_coconut.typing.Sequence[_coconut_typevar_A_0]', rebuild: '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_S_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def before(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def focus(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def after(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def rebuild(self) -> '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_S_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields__Level(_coconut.NamedTuple("_Level", [("before", '_coconut.typing.Sequence[_coconut_typevar_A_0]'), ("focus", '_coconut_typevar_A_0'), ("after", '_coconut.typing.Sequence[_coconut_typevar_A_0]'), ("rebuild", '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_S_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class _Level(_coconut_data_fields__Level[_coconut_typevar_S_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
    """The values beside each other at one level, and how to rebuild what they're in."""  #24 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('before', 'focus', 'after', 'rebuild')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        before: _coconut.typing.Sequence[_coconut_typevar_A_0]  #23 (line in Coconut source)
        focus: _coconut_typevar_A_0  #23 (line in Coconut source)
        after: _coconut.typing.Sequence[_coconut_typevar_A_0]  #23 (line in Coconut source)
        rebuild: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_S_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, focus, after, rebuild,) = _coconut.data_field_getters(4)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def close(self) -> _coconut_typevar_S_0:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.rebuild)([*self.before, self.focus, *self.after])  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'focus', 'after', 'rebuild'))  #26 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Zipper(_coconut.typing.Tuple['T.Tuple[_Level[T.Any, _coconut_typevar_A_1], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_1]):  #29 (line in Coconut source)
        __match_args__ = ('levels',)  #29 (line in Coconut source)
        def __new__(cls, levels: 'T.Tuple[_Level[T.Any, _coconut_typevar_A_1], ...]') -> 'Zipper[_coconut.typing.Any, _coconut_typevar_A_1]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def levels(self) -> 'T.Tuple[_Level[T.Any, _coconut_typevar_A_1], ...]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Zipper(_coconut.NamedTuple("Zipper", [("levels", 'T.Tuple[_Level[T.Any, _coconut_typevar_A_1], ...]')]), _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_1]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Zipper(_coconut_data_fields_Zipper[_coconut_typevar_S_1, _coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_S_1, _coconut_typevar_A_1]):  #29 (line in Coconut source)
    """
    data Zipper from to
    -- a value, and a place in it. Zippers are equal if their values and
    --  their places are.
    """  #34 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('levels',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        levels: T.Tuple[_Level[T.Any, _coconut_typevar_A_1], ...]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (levels,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __show__(self) -> str:  #36 (line in Coconut source)
        return "Zipper"  #36 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #38 (line in Coconut source)
        return ((_coconut.isinstance)(other, Zipper)  #39 (line in Coconut source)
            and _path(self) == _path(other)  #40 (line in Coconut source)
            and fromZipper(self) == fromZipper(other))  #41 (line in Coconut source)


    def __hash__(self) -> int:  #44 (line in Coconut source)
        return hash(_path(self))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('levels',))  #44 (line in Coconut source)

def _path(z: Zipper[T.Any, T.Any]) -> T.List[int]:  #47 (line in Coconut source)
    return [len(level.before) for level in z.levels]  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #47 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    _coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #52 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def _enter(xs: _coconut.typing.Sequence[_coconut_typevar_A_2], rebuild: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_2]], _coconut_typevar_S_2]) -> Maybe[_Level[_coconut_typevar_S_2, _coconut_typevar_A_2]]:  #52 (line in Coconut source)
        """The first of some values."""  #52 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #55 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) == 0:  #55 (line in Coconut source)
            return nothing  #55 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #56 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and not _coconut.isinstance(xs, (_coconut.str, _coconut.bytes)) and _coconut.len(xs) >= 1:  #56 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #56 (line in Coconut source)
            return Just(_Level([], x, _coconut_case_xs_0, rebuild))  #56 (line in Coconut source)


        raise _coconut.NotImplementedError  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('1 xs, rebuild')  #52 (line in Coconut source)
    def _enter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """The first of some values."""  #52 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                return nothing  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rebuild" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rebuild")  #56 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #56 (line in Coconut source)
                    _coconut_match_set_name_rebuild = _coconut_match_temp_2  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.list(_coconut_match_temp_1)[1:]  #56 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #56 (line in Coconut source)
                rebuild = _coconut_match_set_name_rebuild  #56 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #56 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs, rebuild)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_Level([], x, xs, rebuild))  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enter[S, A]', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #59 (line in Coconut source)

def zipper(x: _coconut_typevar_A_3) -> Zipper[_coconut_typevar_A_3, _coconut_typevar_A_3]:  #59 (line in Coconut source)
    """
    zipper :: Uniplate to => to -> Zipper to to
    -- at the whole value
    """  #63 (line in Coconut source)
    return Zipper((_Level([], x, [], _coconut.operator.itemgetter((0))),))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipper)  #59 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def zipperBi(tp: T.Any, x: _coconut_typevar_S_3) -> Maybe[Zipper[_coconut_typevar_S_3, T.Any]]:  #67 (line in Coconut source)
    """
    zipperBi :: Biplate from to => from -> Maybe (Zipper from to)
    -- at the first of the outermost values of a type (which is given first),
    --  if there is one
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_enter(*biplate(tp, x)).__fmap__)(lambda level: Zipper((level,)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipperBi)  #67 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def _on_level(  #76 (line in Coconut source)
    func: _coconut.typing.Callable[[_Level[T.Any, _coconut_typevar_A_4]], Maybe[_Level[T.Any, _coconut_typevar_A_4]]],  #77 (line in Coconut source)
    z: Zipper[_coconut_typevar_S_4, _coconut_typevar_A_4]  #78 (line in Coconut source)
    ) -> Maybe[Zipper[_coconut_typevar_S_4, _coconut_typevar_A_4]]:  #79 (line in Coconut source)
    """Changes the innermost level."""  #80 (line in Coconut source)
    return _coconut_tail_call_of(func(z.levels[-1]).__fmap__)(lambda level: Zipper((*z.levels[:-1], level)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_level)  #76 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def left(z: Zipper[_coconut_typevar_S_5, _coconut_typevar_A_5]) -> Maybe[Zipper[_coconut_typevar_S_5, _coconut_typevar_A_5]]:  #84 (line in Coconut source)
    """
    left :: Zipper from to -> Maybe (Zipper from to)
    """  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _coconut_where_previous_0(level: _Level[T.Any, _coconut_typevar_A_5]) -> Maybe[_Level[T.Any, _coconut_typevar_A_5]]:  #89 (line in Coconut source)
        _coconut_case_match_to_0 = level.before  #90 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #91 (line in Coconut source)
            _coconut_match_set_name_init = _coconut.unmatched  #91 (line in Coconut source)
            x = _coconut.unmatched  #91 (line in Coconut source)
            init = _coconut.unmatched  #91 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[-1]  #91 (line in Coconut source)
            _coconut_match_temp_4 = _coconut.list(_coconut_case_match_to_0)[:-1]  #91 (line in Coconut source)
            _coconut_match_set_name_init = _coconut_match_temp_4  #91 (line in Coconut source)
            _coconut_case_match_check_0 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_0:  #91 (line in Coconut source)
            x = _coconut_match_set_name_x  #91 (line in Coconut source)
            init = _coconut_match_set_name_init  #91 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case init + [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #91 (line in Coconut source)
                _Level(init, x, [level.focus, *level.after], level.rebuild))  #92 (line in Coconut source)
        return nothing  #94 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_previous_0, None, lambda: {"_Level": lambda: _Level, "T": lambda: T, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5, "Maybe": lambda: Maybe})  #89 (line in Coconut source)


    return _coconut_tail_call_of(_on_level)(_coconut_where_previous_0, z)  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #84 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def right(z: Zipper[_coconut_typevar_S_6, _coconut_typevar_A_6]) -> Maybe[Zipper[_coconut_typevar_S_6, _coconut_typevar_A_6]]:  #97 (line in Coconut source)
    """
    right :: Zipper from to -> Maybe (Zipper from to)
    """  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _coconut_where_following_0(level: _Level[T.Any, _coconut_typevar_A_6]) -> Maybe[_Level[T.Any, _coconut_typevar_A_6]]:  #102 (line in Coconut source)
        _coconut_case_match_to_1 = level.after  #103 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #104 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #104 (line in Coconut source)
            x = _coconut.unmatched  #104 (line in Coconut source)
            rest = _coconut.unmatched  #104 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #104 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_1[0]  #104 (line in Coconut source)
            _coconut_match_temp_5 = _coconut.list(_coconut_case_match_to_1)[1:]  #104 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_5  #104 (line in Coconut source)
            _coconut_case_match_check_1 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_1:  #104 (line in Coconut source)
            x = _coconut_match_set_name_x  #104 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #104 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #104 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #104 (line in Coconut source)
                _Level([*level.before, level.focus], x, rest, level.rebuild))  #105 (line in Coconut source)
        return nothing  #107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_following_0, None, lambda: {"_Level": lambda: _Level, "T": lambda: T, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6, "Maybe": lambda: Maybe})  #102 (line in Coconut source)


    return _coconut_tail_call_of(_on_level)(_coconut_where_following_0, z)  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #97 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def down(z: Zipper[_coconut_typevar_S_7, _coconut_typevar_A_7]) -> Maybe[Zipper[_coconut_typevar_S_7, _coconut_typevar_A_7]]:  #110 (line in Coconut source)
    """
    down :: Uniplate to => Zipper from to -> Maybe (Zipper from to)
    -- to the first child
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_enter(*uniplate(hole(z))).__fmap__)(lambda level: Zipper((*z.levels, level)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(down)  #110 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def up(z: Zipper[_coconut_typevar_S_8, _coconut_typevar_A_8]) -> Maybe[Zipper[_coconut_typevar_S_8, _coconut_typevar_A_8]]:  #118 (line in Coconut source)
    """
    up :: Zipper from to -> Maybe (Zipper from to)
    -- to the value that this one is a child of
    """  #122 (line in Coconut source)
    if len(z.levels) > 1:  #123 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_up(z))  #123 (line in Coconut source)
    return nothing  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(up)  #118 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #126 (line in Coconut source)

def _up(z: Zipper[_coconut_typevar_S_9, _coconut_typevar_A_9]) -> Zipper[_coconut_typevar_S_9, _coconut_typevar_A_9]:  #126 (line in Coconut source)
    *_coconut_where_outer_0, _coconut_where_level_0, _coconut_where_inner_0 = z.levels  #129 (line in Coconut source)


    return Zipper(  #126 (line in Coconut source)
        (*_coconut_where_outer_0, _coconut_where_level_0._replace(focus=_coconut_where_inner_0.close())))  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up)  #126 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #132 (line in Coconut source)

def hole(z: Zipper[_coconut_typevar_S_10, _coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #132 (line in Coconut source)
    """
    hole :: Zipper from to -> to
    -- the value at this place
    """  #136 (line in Coconut source)
    return z.levels[-1].focus  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hole)  #132 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #140 (line in Coconut source)

def replaceHole(x: _coconut_typevar_A_11, z: Zipper[_coconut_typevar_S_11, _coconut_typevar_A_11]) -> Zipper[_coconut_typevar_S_11, _coconut_typevar_A_11]:  #140 (line in Coconut source)
    """
    replaceHole :: to -> Zipper from to -> Zipper from to
    """  #143 (line in Coconut source)
    return Zipper((*z.levels[:-1], z.levels[-1]._replace(focus=x)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceHole)  #140 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def fromZipper(z: Zipper[_coconut_typevar_S_12, _coconut_typevar_A_12]) -> _coconut_typevar_S_12:  #147 (line in Coconut source)
    """
    fromZipper :: Zipper from to -> from
    -- the whole value, with the changes that have been made to it
    """  #151 (line in Coconut source)
    while True:  #147 (line in Coconut source)
        if len(z.levels) == 1:  #152 (line in Coconut source)
            return _coconut_tail_call_of(z.levels[0].close)()  #152 (line in Coconut source)
        try:  #152 (line in Coconut source)
            _coconut_tre_check_0 = fromZipper is _coconut_recursive_func_0  #152 (line in Coconut source)
        except _coconut.NameError:  #152 (line in Coconut source)
            _coconut_tre_check_0 = False  #152 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #152 (line in Coconut source)
            (z,) = (_up(z),)  #152 (line in Coconut source)
            continue  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            return _coconut_tail_call_of(fromZipper)(_up(z))  #152 (line in Coconut source)
        return None  #147 (line in Coconut source)


_coconut_recursive_func_0 = fromZipper  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromZipper)  #147 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "Zipper",  #156 (line in Coconut source)
    "zipper",  #157 (line in Coconut source)
    "zipperBi",  #158 (line in Coconut source)
    "left",  #159 (line in Coconut source)
    "right",  #160 (line in Coconut source)
    "down",  #161 (line in Coconut source)
    "up",  #162 (line in Coconut source)
    "hole",  #163 (line in Coconut source)
    "replaceHole",  #164 (line in Coconut source)
    "fromZipper"]  #165 (line in Coconut source)
