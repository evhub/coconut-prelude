#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5c48463

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Range: ranges of anything that has an order, each of whose ends is in the range
(Closed) or not (Open), as in hgeometry-combinatorial.

    1 `inRange` OpenRange(5, 10)
    # False
    prettyShow(Range(Open(0), Closed(10)))
    # "(0,10]"
    OpenRange(1, 10) `intersect` ClosedRange(5, 12)
    # Range(Closed(5), Open(10))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Read  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #17 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #18 (line in Coconut source)
from prelude.Data.Intersection import intersect  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_EndPoint: 'EndPoint[_coconut.typing.Any]'  #22 (line in Coconut source)
@deriving(Read)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('EndPoint'))  #22 (line in Coconut source)
class _coconut_union_EndPoint(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data EndPoint a = Open a | Closed a
    -- an end is less than another one if it lets in less above it
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_EndPoint[_coconut.typing.Any]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EndPoint[_coconut.typing.Any]]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Open', 'Closed')  #22 (line in Coconut source)

    if TYPE_CHECKING:  #30 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> EndPoint[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #30 (line in Coconut source)
                if _coconut.isinstance(self, Open) or _coconut.isinstance(self, Closed):  #30 (line in Coconut source)
                    pass  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #30 (line in Coconut source)
            if _coconut.isinstance(self, Open):  #32 (line in Coconut source)
                _coconut_case_x_0 = self.x  #32 (line in Coconut source)
                return Open(func(_coconut_case_x_0))  #32 (line in Coconut source)
            if _coconut.isinstance(self, Closed):  #33 (line in Coconut source)
                _coconut_case_x_1 = self.x  #33 (line in Coconut source)
                return Closed(func(_coconut_case_x_1))  #33 (line in Coconut source)

            raise _coconut.NotImplementedError  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #30 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Open):  #32 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Open, 'Open', 1)  #32 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #32 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)
                    func = _coconut_match_set_name_func  #32 (line in Coconut source)

                    return Open(func(x))  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Closed):  #33 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Closed, 'Closed', 1)  #33 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #33 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)
                    func = _coconut_match_set_name_func  #33 (line in Coconut source)

                    return Closed(func(x))  #33 (line in Coconut source)


            if _coconut_match_check_0 is False:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




    def __toList__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
        return [self.x,]  #35 (line in Coconut source)


    def _key(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        return (self.x, (_coconut.isinstance)(self, Closed))  #37 (line in Coconut source)


    def __lt__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        return self._key() < other._key()  #39 (line in Coconut source)


    def __le__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return self._key() <= other._key()  #41 (line in Coconut source)


    def __gt__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return self._key() > other._key()  #43 (line in Coconut source)


    def __ge__(self: _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]], other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return self._key() >= other._key()  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_Open(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('x',)  #27 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_Open(_coconut.NamedTuple("Open", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class Open(_coconut_union_EndPoint[_coconut_typevar_A_0], _coconut_data_fields_Open[_coconut_typevar_A_0], _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('x',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        x: _coconut_typevar_A_0  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Closed(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('x',)  #28 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Closed(_coconut.NamedTuple("Closed", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Closed(_coconut_union_EndPoint[_coconut_typevar_A_0], _coconut_data_fields_Closed[_coconut_typevar_A_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('x',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        x: _coconut_typevar_A_0  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    EndPoint: _coconut.typing.TypeAlias = _coconut.typing.Union[Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]]  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_EndPoint.__union_variants__ = (Open, Closed)  #22 (line in Coconut source)
    _coconut_union_EndPoint.__union__ = _coconut_union_EndPoint  #22 (line in Coconut source)
    EndPoint = _coconut_union_EndPoint  #22 (line in Coconut source)

def isOpen(end: EndPoint[T.Any]) -> bool:  #48 (line in Coconut source)
    """
    isOpen :: EndPoint a -> Bool
    """  #51 (line in Coconut source)
    return (_coconut.isinstance)(end, Open)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOpen)  #48 (line in Coconut source)


def isClosed(end: EndPoint[T.Any]) -> bool:  #55 (line in Coconut source)
    """
    isClosed :: EndPoint a -> Bool
    """  #58 (line in Coconut source)
    return (_coconut.isinstance)(end, Closed)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClosed)  #55 (line in Coconut source)


unEndPoint = lens(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), lambda end, x: end.__fmap__(lambda _: x))  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #71 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.data_own.contains, _coconut.typing.Tuple['EndPoint[_coconut_typevar_A_1]', 'EndPoint[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #66 (line in Coconut source)
        def __new__(cls, lower: 'EndPoint[_coconut_typevar_A_1]', upper: 'EndPoint[_coconut_typevar_A_1]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def lower(self) -> 'EndPoint[_coconut_typevar_A_1]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def upper(self) -> 'EndPoint[_coconut_typevar_A_1]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.NamedTuple("Range", [("lower", 'EndPoint[_coconut_typevar_A_1]'), ("upper", 'EndPoint[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
@deriving(Read)  #65 (line in Coconut source)
class Range(_coconut_data_fields_Range[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
    """
    data Range a = Range (EndPoint a) (EndPoint a)
    """  #69 (line in Coconut source)

    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        lower: EndPoint[_coconut_typevar_A_1]  #66 (line in Coconut source)
        upper: EndPoint[_coconut_typevar_A_1]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    @_coconut_tco  #71 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Range[_coconut_typevar_B_1]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Range)(  #71 (line in Coconut source)
            self.lower.__fmap__(func), self.upper.__fmap__(func))  #72 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #75 (line in Coconut source)
        return [self.lower.x, self.upper.x]  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #77 (line in Coconut source)
        return _coconut_tail_call_of((inRange))(x, self)  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #79 (line in Coconut source)
        if (isinstance)(other, Range):  #80 (line in Coconut source)
            return _coconut_tail_call_of(_common)(self, other)  #80 (line in Coconut source)
        return None  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #79 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def OpenRange(low: _coconut_typevar_A_2, high: _coconut_typevar_A_2) -> Range[_coconut_typevar_A_2]:  #84 (line in Coconut source)
    """
    pattern OpenRange :: a -> a -> Range a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(Range)(Open(low), Open(high))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(OpenRange)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def ClosedRange(low: _coconut_typevar_A_3, high: _coconut_typevar_A_3) -> Range[_coconut_typevar_A_3]:  #91 (line in Coconut source)
    """
    pattern ClosedRange :: a -> a -> Range a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(Range)(Closed(low), Closed(high))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ClosedRange)  #91 (line in Coconut source)


lower = lens(((lambda _coconut_obj: _coconut_obj.lower) if TYPE_CHECKING else _coconut.operator.attrgetter("lower")), lambda r, end: Range(end, r.upper))  #98 (line in Coconut source)

upper = lens(((lambda _coconut_obj: _coconut_obj.upper) if TYPE_CHECKING else _coconut.operator.attrgetter("upper")), lambda r, end: Range(r.lower, end))  #100 (line in Coconut source)


def prettyShow(r: Range[T.Any]) -> str:  #103 (line in Coconut source)
    """
    prettyShow :: Show a => Range a -> String
    -- as in mathematics: "[0,10)"
    """  #107 (line in Coconut source)
    return f"{'(' if isOpen(r.lower) else '['}{r.lower.x},{r.upper.x}{')' if isOpen(r.upper) else ']'}"  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyShow)  #103 (line in Coconut source)


def inRange(x: T.Any, r: Range[T.Any]) -> bool:  #111 (line in Coconut source)
    """
    inRange :: Ord a => a -> Range a -> Bool
    """  #114 (line in Coconut source)
    return (r.lower.x < x if isOpen(r.lower) else r.lower.x <= x) and (  #115 (line in Coconut source)
        x < r.upper.x if isOpen(r.upper) else x <= r.upper.x)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #111 (line in Coconut source)


def width(r: Range[T.Any]) -> T.Any:  #120 (line in Coconut source)
    """
    width :: Num r => Range r -> r
    """  #123 (line in Coconut source)
    return r.upper.x - r.lower.x  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #120 (line in Coconut source)


def midPoint(r: Range[T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    midPoint :: Fractional r => Range r -> r
    """  #130 (line in Coconut source)
    return r.lower.x + width(r) / 2  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(midPoint)  #127 (line in Coconut source)


def clampTo(r: Range[T.Any], x: T.Any) -> T.Any:  #134 (line in Coconut source)
    """
    clampTo :: Ord r => Range r -> r -> r
    -- the value of the range that's closest to x, as if it were closed
    """  #138 (line in Coconut source)
    return min(max(x, r.lower.x), r.upper.x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clampTo)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def isValidRange(r: Range[T.Any]) -> bool:  #142 (line in Coconut source)
    """
    isValidRange :: Ord a => Range a -> Bool
    -- whether there's anything in it
    """  #146 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        return r.lower.x < r.upper.x or (  #147 (line in Coconut source)
            r.lower.x == r.upper.x and isClosed(r.lower) and isClosed(r.upper))  #148 (line in Coconut source)
    else:  #147 (line in Coconut source)
        _coconut_tail_operand_0 = r.lower.x < r.upper.x  #147 (line in Coconut source)
        if _coconut_tail_operand_0:  #148 (line in Coconut source)
            return _coconut_tail_operand_0  #148 (line in Coconut source)
        _coconut_tail_operand_0 = r.lower.x == r.upper.x  #148 (line in Coconut source)
        if not _coconut_tail_operand_0:  #148 (line in Coconut source)
            return _coconut_tail_operand_0  #148 (line in Coconut source)
        _coconut_tail_operand_0 = isClosed(r.lower)  #148 (line in Coconut source)
        if not _coconut_tail_operand_0:  #148 (line in Coconut source)
            return _coconut_tail_operand_0  #148 (line in Coconut source)
        return _coconut_tail_call_of(isClosed)(r.upper)  #148 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidRange)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _valid(r: Range[T.Any]) -> Maybe[Range[T.Any]]:  #152 (line in Coconut source)
    if isValidRange(r):  #153 (line in Coconut source)
        return _coconut_tail_call_of(Just)(r)  #153 (line in Coconut source)
    return nothing  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def clipLower(end: EndPoint[T.Any], r: Range[T.Any]) -> Maybe[Range[T.Any]]:  #157 (line in Coconut source)
    """
    clipLower :: Ord a => EndPoint a -> Range a -> Maybe (Range a)
    -- the part of a range that's above an end
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_valid)(Range(max(end, r.lower, key=(lambda e: (e.x, isOpen(e)))), r.upper))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipLower)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def clipUpper(end: EndPoint[T.Any], r: Range[T.Any]) -> Maybe[Range[T.Any]]:  #165 (line in Coconut source)
    """
    clipUpper :: Ord a => EndPoint a -> Range a -> Maybe (Range a)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_valid)(Range(r.lower, min(end, r.upper)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clipUpper)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _common(r: Range[T.Any], s: Range[T.Any]) -> T.Any:  #172 (line in Coconut source)
    _coconut_where_found_0: T.Any = _valid(  #175 (line in Coconut source)
        Range(  #176 (line in Coconut source)
            max(r.lower, s.lower, key=(lambda e: (e.x, isOpen(e)))), min(r.upper, s.upper)))  #177 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #173 (line in Coconut source)
        return _coconut_where_found_0.x  #173 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #172 (line in Coconut source)


def covers(r: Range[T.Any], s: Range[T.Any]) -> bool:  #182 (line in Coconut source)
    """
    covers :: Ord a => Range a -> Range a -> Bool
    -- whether all of the second range is in the first one
    """  #186 (line in Coconut source)
    return ((intersect)(r, s)) == s  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(covers)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def shiftLeft(x: T.Any, r: Range[T.Any]) -> Range[T.Any]:  #190 (line in Coconut source)
    """
    shiftLeft :: Num r => r -> Range r -> Range r
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(shiftRight)(-x, r)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftLeft)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def shiftRight(x: T.Any, r: Range[T.Any]) -> Range[T.Any]:  #197 (line in Coconut source)
    """
    shiftRight :: Num r => r -> Range r -> Range r
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(r.__fmap__)((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftRight)  #197 (line in Coconut source)


__all__ = [  #204 (line in Coconut source)
    "clampTo",  #205 (line in Coconut source)
    "clipLower",  #206 (line in Coconut source)
    "clipUpper",  #207 (line in Coconut source)
    "Closed",  #208 (line in Coconut source)
    "ClosedRange",  #209 (line in Coconut source)
    "covers",  #210 (line in Coconut source)
    "EndPoint",  #211 (line in Coconut source)
    "inRange",  #212 (line in Coconut source)
    "isClosed",  #213 (line in Coconut source)
    "isOpen",  #214 (line in Coconut source)
    "isValidRange",  #215 (line in Coconut source)
    "lower",  #216 (line in Coconut source)
    "midPoint",  #217 (line in Coconut source)
    "Open",  #218 (line in Coconut source)
    "OpenRange",  #219 (line in Coconut source)
    "prettyShow",  #220 (line in Coconut source)
    "Range",  #221 (line in Coconut source)
    "shiftLeft",  #222 (line in Coconut source)
    "shiftRight",  #223 (line in Coconut source)
    "unEndPoint",  #224 (line in Coconut source)
    "upper",  #225 (line in Coconut source)
    "width"]  #226 (line in Coconut source)
