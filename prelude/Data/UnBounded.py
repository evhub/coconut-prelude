#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6b1d6719

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/UnBounded.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.UnBounded: values with an infinity above them, below them, or both, as in
hgeometry-combinatorial.

    Val(3) < MaxInfinity()
    ValB(3) > Bottom()
    unBoundedToMaybe(Val(3))
    # Just(3)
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




from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Top: 'Top[_coconut.typing.Any]'  #17 (line in Coconut source)
@deriving(Ord)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Top'))  #17 (line in Coconut source)
class _coconut_union_Top(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    data Top a = ValT a | Top
    -- a's values, and one that's greater than all of them
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Top[_coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Top[_coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('ValT', 'Infinite')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #25 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[ValT[_coconut_typevar_A_0], Infinite[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Top[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #25 (line in Coconut source)
                if _coconut.isinstance(self, ValT) or _coconut.isinstance(self, Infinite):  #25 (line in Coconut source)
                    pass  #25 (line in Coconut source)
                else:  #25 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #25 (line in Coconut source)
            if _coconut.isinstance(self, ValT):  #27 (line in Coconut source)
                x = self.x  #27 (line in Coconut source)
                return ValT(func(x))  #27 (line in Coconut source)
            if _coconut.isinstance(self, Infinite):  #28 (line in Coconut source)
                return Infinite()  #28 (line in Coconut source)


            raise _coconut.NotImplementedError  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #25 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ValT):  #27 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, ValT, 'ValT', 1)  #27 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #27 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    func = _coconut_match_set_name_func  #27 (line in Coconut source)

                    return ValT(func(x))  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Infinite):  #28 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Infinite, 'Infinite', 0)  #28 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)

                    return Infinite()  #28 (line in Coconut source)



            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_ValT(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('x',)  #22 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_ValT(_coconut.NamedTuple("ValT", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class ValT(_coconut_union_Top[_coconut_typevar_A_0], _coconut_data_fields_ValT[_coconut_typevar_A_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #22 (line in Coconut source)
class Infinite(_coconut_union_Top[_coconut_typevar_A_0], _coconut.collections.namedtuple("Infinite", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    Top: _coconut.typing.TypeAlias = _coconut.typing.Union[ValT[_coconut_typevar_A_0], Infinite[_coconut_typevar_A_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Top.__union_variants__ = (ValT, Infinite)  #17 (line in Coconut source)
    _coconut_union_Top.__union__ = _coconut_union_Top  #17 (line in Coconut source)
    Top = _coconut_union_Top  #17 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Bottom_: 'Bottom_[_coconut.typing.Any]'  #32 (line in Coconut source)
@deriving(Ord)  #31 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Bottom_'))  #32 (line in Coconut source)
class _coconut_union_Bottom_(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #32 (line in Coconut source)
    """
    data Bottom a = Bottom | ValB a
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Bottom_[_coconut.typing.Any]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Bottom_[_coconut.typing.Any]]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Bottom', 'ValB')  #32 (line in Coconut source)

    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Bottom[_coconut_typevar_A_1], ValB[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Bottom_[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #39 (line in Coconut source)
                if _coconut.isinstance(self, Bottom) or _coconut.isinstance(self, ValB):  #39 (line in Coconut source)
                    pass  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #39 (line in Coconut source)
            if _coconut.isinstance(self, Bottom):  #41 (line in Coconut source)
                return Bottom()  #41 (line in Coconut source)
            if _coconut.isinstance(self, ValB):  #42 (line in Coconut source)
                x = self.x  #42 (line in Coconut source)
                return ValB(func(x))  #42 (line in Coconut source)


            raise _coconut.NotImplementedError  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #39 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            if not _coconut_match_check_1:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Bottom):  #41 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, Bottom, 'Bottom', 0)  #41 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)

                    return Bottom()  #41 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ValB):  #42 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, ValB, 'ValB', 1)  #42 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #42 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_1 = True  #42 (line in Coconut source)
                if _coconut_match_check_1:  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)
                    func = _coconut_match_set_name_func  #42 (line in Coconut source)

                    return ValB(func(x))  #42 (line in Coconut source)



            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
class Bottom(_coconut_union_Bottom_[_coconut_typevar_A_1], _coconut.collections.namedtuple("Bottom", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_ValB(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __match_args__ = ('x',)  #37 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_1'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_1':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_ValB(_coconut.NamedTuple("ValB", [("x", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class ValB(_coconut_union_Bottom_[_coconut_typevar_A_1], _coconut_data_fields_ValB[_coconut_typevar_A_1], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('x',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        x: _coconut_typevar_A_1  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    Bottom_: _coconut.typing.TypeAlias = _coconut.typing.Union[Bottom[_coconut_typevar_A_1], ValB[_coconut_typevar_A_1]]  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Bottom_.__union_variants__ = (Bottom, ValB)  #32 (line in Coconut source)
    _coconut_union_Bottom_.__union__ = _coconut_union_Bottom_  #32 (line in Coconut source)
    Bottom_ = _coconut_union_Bottom_  #32 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_UnBounded: 'UnBounded[_coconut.typing.Any]'  #46 (line in Coconut source)
@deriving(Ord)  #45 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UnBounded'))  #46 (line in Coconut source)
class _coconut_union_UnBounded(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #46 (line in Coconut source)
    """
    data UnBounded a = MinInfinity | Val a | MaxInfinity
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_UnBounded[_coconut.typing.Any]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UnBounded[_coconut.typing.Any]]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('MinInfinity', 'Val', 'MaxInfinity')  #46 (line in Coconut source)

    if TYPE_CHECKING:  #54 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[MinInfinity[_coconut_typevar_A_2], Val[_coconut_typevar_A_2], MaxInfinity[_coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> UnBounded[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #54 (line in Coconut source)
                if _coconut.isinstance(self, MinInfinity) or _coconut.isinstance(self, Val) or _coconut.isinstance(self, MaxInfinity):  #54 (line in Coconut source)
                    pass  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #54 (line in Coconut source)
            if _coconut.isinstance(self, MinInfinity):  #56 (line in Coconut source)
                return MinInfinity()  #56 (line in Coconut source)
            if _coconut.isinstance(self, Val):  #57 (line in Coconut source)
                x = self.x  #57 (line in Coconut source)
                return Val(func(x))  #57 (line in Coconut source)
            if _coconut.isinstance(self, MaxInfinity):  #58 (line in Coconut source)
                return MaxInfinity()  #58 (line in Coconut source)


            raise _coconut.NotImplementedError  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #54 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #54 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
            if not _coconut_match_check_2:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, MinInfinity):  #56 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, MinInfinity, 'MinInfinity', 0)  #56 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)

                    return MinInfinity()  #56 (line in Coconut source)

            if not _coconut_match_check_2:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Val):  #57 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Val, 'Val', 1)  #57 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_13  #57 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_2 = True  #57 (line in Coconut source)
                if _coconut_match_check_2:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    func = _coconut_match_set_name_func  #57 (line in Coconut source)

                    return Val(func(x))  #57 (line in Coconut source)

            if not _coconut_match_check_2:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, MaxInfinity):  #58 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, MaxInfinity, 'MaxInfinity', 0)  #58 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_2 = True  #58 (line in Coconut source)
                if _coconut_match_check_2:  #58 (line in Coconut source)

                    return MaxInfinity()  #58 (line in Coconut source)



            if _coconut_match_check_2 is False:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
class MinInfinity(_coconut_union_UnBounded[_coconut_typevar_A_2], _coconut.collections.namedtuple("MinInfinity", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_Val(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #51 (line in Coconut source)
        __match_args__ = ('x',)  #51 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_Val(_coconut.NamedTuple("Val", [("x", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class Val(_coconut_union_UnBounded[_coconut_typevar_A_2], _coconut_data_fields_Val[_coconut_typevar_A_2], _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('x',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        x: _coconut_typevar_A_2  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #51 (line in Coconut source)
class MaxInfinity(_coconut_union_UnBounded[_coconut_typevar_A_2], _coconut.collections.namedtuple("MaxInfinity", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    UnBounded: _coconut.typing.TypeAlias = _coconut.typing.Union[MinInfinity[_coconut_typevar_A_2], Val[_coconut_typevar_A_2], MaxInfinity[_coconut_typevar_A_2]]  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_UnBounded.__union_variants__ = (MinInfinity, Val, MaxInfinity)  #46 (line in Coconut source)
    _coconut_union_UnBounded.__union__ = _coconut_union_UnBounded  #46 (line in Coconut source)
    UnBounded = _coconut_union_UnBounded  #46 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def topToMaybe(x: Top[_coconut_typevar_A_3]) -> Maybe[_coconut_typevar_A_3]:  #61 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #61 (line in Coconut source)
            if _coconut.isinstance(x, ValT) or _coconut.isinstance(x, Infinite):  #61 (line in Coconut source)
                pass  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(x)  #61 (line in Coconut source)
        if _coconut.isinstance(x, ValT):  #63 (line in Coconut source)
            _coconut_case_x_0 = x.x  #63 (line in Coconut source)
            """
        topToMaybe :: Top a -> Maybe a
        """  #66 (line in Coconut source)
            return Just(_coconut_case_x_0)  #67 (line in Coconut source)
        if _coconut.isinstance(x, Infinite):  #68 (line in Coconut source)
            return nothing  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('1 x')  #61 (line in Coconut source)
    def topToMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_3:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, ValT):  #63 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, ValT, 'ValT', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_3 = True  #63 (line in Coconut source)
            if _coconut_match_check_3:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                """
        topToMaybe :: Top a -> Maybe a
        """  #66 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x)  #67 (line in Coconut source)

        if not _coconut_match_check_3:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Infinite):  #68 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Infinite, 'Infinite', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_3 = True  #68 (line in Coconut source)
            if _coconut_match_check_3:  #68 (line in Coconut source)

                return nothing  #68 (line in Coconut source)



        if _coconut_match_check_3 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def topToMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def bottomToMaybe(x: Bottom_[_coconut_typevar_A_4]) -> Maybe[_coconut_typevar_A_4]:  #71 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #71 (line in Coconut source)
            if _coconut.isinstance(x, ValB) or _coconut.isinstance(x, Bottom):  #71 (line in Coconut source)
                pass  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(x)  #71 (line in Coconut source)
        if _coconut.isinstance(x, ValB):  #73 (line in Coconut source)
            _coconut_case_x_1 = x.x  #73 (line in Coconut source)
            """
        bottomToMaybe :: Bottom a -> Maybe a
        """  #76 (line in Coconut source)
            return Just(_coconut_case_x_1)  #77 (line in Coconut source)
        if _coconut.isinstance(x, Bottom):  #78 (line in Coconut source)
            return nothing  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('1 x')  #71 (line in Coconut source)
    def bottomToMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not _coconut_match_check_4:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, ValB):  #73 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, ValB, 'ValB', 1)  #73 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_4 = True  #73 (line in Coconut source)
            if _coconut_match_check_4:  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                """
        bottomToMaybe :: Bottom a -> Maybe a
        """  #76 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x)  #77 (line in Coconut source)

        if not _coconut_match_check_4:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Bottom):  #78 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Bottom, 'Bottom', 0)  #78 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_4 = True  #78 (line in Coconut source)
            if _coconut_match_check_4:  #78 (line in Coconut source)

                return nothing  #78 (line in Coconut source)



        if _coconut_match_check_4 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bottomToMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def unBoundedToMaybe(x: UnBounded[_coconut_typevar_A_5]) -> Maybe[_coconut_typevar_A_5]:  #81 (line in Coconut source)

        if _coconut.isinstance(x, Val):  #83 (line in Coconut source)
            _coconut_case_x_2 = x.x  #83 (line in Coconut source)
            """
        unBoundedToMaybe :: UnBounded a -> Maybe a
        """  #86 (line in Coconut source)
            return Just(_coconut_case_x_2)  #87 (line in Coconut source)
        return nothing  #88 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('1 x')  #81 (line in Coconut source)
    def unBoundedToMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_5:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Val):  #83 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, Val, 'Val', 1)  #83 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_5 = True  #83 (line in Coconut source)
            if _coconut_match_check_5:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                """
        unBoundedToMaybe :: UnBounded a -> Maybe a
        """  #86 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x)  #87 (line in Coconut source)

        if not _coconut_match_check_5:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_5 = True  #88 (line in Coconut source)
            if _coconut_match_check_5:  #88 (line in Coconut source)

                return nothing  #88 (line in Coconut source)



        if _coconut_match_check_5 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unBoundedToMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




__all__ = [  #91 (line in Coconut source)
    "Top",  #92 (line in Coconut source)
    "ValT",  #93 (line in Coconut source)
    "Infinite",  #94 (line in Coconut source)
    "Bottom_",  #95 (line in Coconut source)
    "Bottom",  #96 (line in Coconut source)
    "ValB",  #97 (line in Coconut source)
    "UnBounded",  #98 (line in Coconut source)
    "MinInfinity",  #99 (line in Coconut source)
    "Val",  #100 (line in Coconut source)
    "MaxInfinity",  #101 (line in Coconut source)
    "topToMaybe",  #102 (line in Coconut source)
    "bottomToMaybe",  #103 (line in Coconut source)
    "unBoundedToMaybe"]  #104 (line in Coconut source)
