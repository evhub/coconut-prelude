#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x66c39c84

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Control/Applicative/Trans/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative.Trans.Free (the free package): the free applicative
transformer, programs of instructions that don't depend on each other's results,
with the structure of another functor g around each step.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import Pure as _PurePlaceholder  #9 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import alt  #10 (line in Coconut source)
from prelude.base.classes import ap  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import empty  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.Control.Applicative.Free import Ap as _FreeAp  #11 (line in Coconut source)
from prelude.Control.Applicative.Free import liftAp  #12 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ApF: 'ApF[_coconut.typing.Any]'  #16 (line in Coconut source)
class _coconut_union_ApF(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data ApF f g a = Pure a | Ap (f x) (ApT f g (x -> a))
    """  #19 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ApF[_coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ApF[_coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Ap')  #16 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ApF[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)
            if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Ap):  #24 (line in Coconut source)
                pass  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(self)  #24 (line in Coconut source)

    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ApF[T.Any]'}, classdict=_coconut.locals())  #24 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #26 (line in Coconut source)
                    x = _coconut_sentinel  #26 (line in Coconut source)
                    func = _coconut_sentinel  #26 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #26 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #26 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    x = _coconut_match_set_name_x  #26 (line in Coconut source)
                    func = _coconut_match_set_name_func  #26 (line in Coconut source)

                    return Pure(func(x))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_sentinel  #27 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #27 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #27 (line in Coconut source)
                    fx = _coconut_sentinel  #27 (line in Coconut source)
                    rest = _coconut_sentinel  #27 (line in Coconut source)
                    func = _coconut_sentinel  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Ap):  #27 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Ap and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Ap, 'Ap', 2)  #27 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #27 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_5[0]  #27 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #27 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #27 (line in Coconut source)
                    func = _coconut_match_set_name_func  #27 (line in Coconut source)

                    return Ap(fx, rest.__fmap__(lambda f: _coconut_base_compose(f, (func, 0, False))))  #27 (line in Coconut source)



            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ApF'))(_coconut_union_ApF)  #16 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('x',)  #20 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Pure(_coconut_union_ApF[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('x',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        x: _coconut_typevar_A_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.Tuple['T.Any', 'ApT[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('fx', 'rest')  #21 (line in Coconut source)
        def __new__(cls, fx: 'T.Any', rest: 'ApT[T.Any]') -> 'Ap[_coconut.typing.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def fx(self) -> 'T.Any':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def rest(self) -> 'ApT[T.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.NamedTuple("Ap", [("fx", 'T.Any'), ("rest", 'ApT[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Ap(_coconut_union_ApF[_coconut_typevar_A_0], _coconut_data_fields_Ap[_coconut_typevar_A_0], _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('fx', 'rest')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        fx: T.Any  #21 (line in Coconut source)
        rest: ApT[T.Any]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx, rest,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx', 'rest'))  #21 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    ApF = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_ApF.__union_variants__ = (Pure, Ap)  #16 (line in Coconut source)
    _coconut_union_ApF.__union__ = _coconut_union_ApF  #16 (line in Coconut source)
    ApF = _coconut_union_ApF  #16 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_ApT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __match_args__ = ('getApT',)  #30 (line in Coconut source)
        def __new__(cls, getApT: 'T.Any') -> 'ApT[_coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def getApT(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_ApT(_coconut.typing.NamedTuple("ApT", [("getApT", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class ApT(_coconut_data_fields_ApT[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #30 (line in Coconut source)
    """
    newtype ApT f g a = ApT {getApT :: g (ApF f g a)}
    -- build one from liftApT, liftApO, pure, fmap, and ap (and alt, if g has it)
    """  #34 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('getApT',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        getApT: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getApT,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    @staticmethod  #35 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ApT[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        return ApT(pure(Pure(x)))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __empty__() -> ApT[T.Any]:  #39 (line in Coconut source)
        return ApT(empty)  #39 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> ApT[_coconut_typevar_B_1]:  #41 (line in Coconut source)
        return ApT(fmap(lambda x: x.__fmap__(func), self.getApT))  #41 (line in Coconut source)


    def __ap__(self, other: T.Any) -> ApT[T.Any]:  #43 (line in Coconut source)
        return ApT(liftA2(_apply, self.getApT, ((asTypeOf)(other, self)).getApT))  #43 (line in Coconut source)


    def __alt__(self, other: ApT[_coconut_typevar_B_2]) -> ApT[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #45 (line in Coconut source)
        return ApT((alt)(self.getApT, other.getApT))  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getApT',))  #45 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def _apply(func: ApF[T.Any], x: ApF[T.Any]) -> ApF[T.Any]:  #48 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: ApF[T.Any], x: ApF[T.Any]) -> None:  #48 (line in Coconut source)
        if _coconut.isinstance(func, Pure) or _coconut.isinstance(func, Ap):  #48 (line in Coconut source)
            pass  #48 (line in Coconut source)
        else:  #48 (line in Coconut source)
            _coconut.match_unhandled(func)  #48 (line in Coconut source)
            if _coconut.isinstance(x, Pure):  #48 (line in Coconut source)
                pass  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(x)  #48 (line in Coconut source)

else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": 'ApF[T.Any]', "x": 'ApF[T.Any]', "return": 'ApF[T.Any]'})  #49 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #48 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                func = _coconut_sentinel  #50 (line in Coconut source)
                x = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Pure):  #50 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Pure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #50 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                func = _coconut_match_set_name_func  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return _coconut_tail_call_of(x.__fmap__)(func)  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                func = _coconut_sentinel  #51 (line in Coconut source)
                x = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Pure):  #51 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Pure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Pure, 'Pure', 1)  #51 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                func = _coconut_match_set_name_func  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return _coconut_tail_call_of(func.__fmap__)(lambda f: f(x))  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #52 (line in Coconut source)
                fx = _coconut_sentinel  #52 (line in Coconut source)
                rest = _coconut_sentinel  #52 (line in Coconut source)
                x = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Ap):  #52 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Ap and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, Ap, 'Ap', 2)  #52 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #52 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_13[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_13[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #52 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                return Ap(fx, rest.__fmap__(lambda f: lambda y: lambda z: f(z)(y)).__ap__(ApT(pure(x))))  #52 (line in Coconut source)



        if _coconut_match_check_1 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




def liftApT(fx: T.Any) -> ApT[T.Any]:  #55 (line in Coconut source)
    """
    liftApT :: Applicative g => f a -> ApT f g a
    -- the program of the one instruction fx
    """  #59 (line in Coconut source)
    return ApT(pure(Ap(fx, ApT.__pure__(ident))))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftApT)  #55 (line in Coconut source)


def liftApO(gx: T.Any) -> ApT[T.Any]:  #63 (line in Coconut source)
    """
    liftApO :: Functor g => g a -> ApT f g a
    -- a program with no instructions, from g
    """  #67 (line in Coconut source)
    return ApT(fmap(Pure, gx))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftApO)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def runApT(nat: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> T.Any:  #71 (line in Coconut source)
    """
    runApT :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApT f g b -> h b
    -- interprets each instruction with nat, and what's around each step with
    --  outer
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_run_outer)(outer, fmap(_coconut_partial(runApF, nat, outer), m.getApT))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApT)  #71 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _run_outer(outer: _coconut.typing.Callable[[T.Any], T.Any], gx: T.Any) -> T.Any:  #80 (line in Coconut source)
        """outer(gx), which is x if it's a g with nothing to it."""  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 outer, gx', {"outer": '_coconut.typing.Callable[[T.Any], T.Any]', "gx": 'T.Any', "return": 'T.Any'})  #81 (line in Coconut source)
    def _run_outer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """outer(gx), which is x if it's a g with nothing to it."""  #80 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_2:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #83 (line in Coconut source)
                x = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _PurePlaceholder):  #83 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_2 = True  #83 (line in Coconut source)
            if _coconut_match_check_2:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return x  #83 (line in Coconut source)

        if not _coconut_match_check_2:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_gx = _coconut_sentinel  #84 (line in Coconut source)
                outer = _coconut_sentinel  #84 (line in Coconut source)
                gx = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("outer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("gx" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("outer")  #84 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("gx")  #84 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_temp_16  #84 (line in Coconut source)
                _coconut_match_set_name_gx = _coconut_match_temp_17  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #84 (line in Coconut source)
                gx = _coconut_match_set_name_gx  #84 (line in Coconut source)

                return _coconut_tail_call_of(outer)(gx)  #84 (line in Coconut source)



        if _coconut_match_check_2 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_outer:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def runApF(nat: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], x: ApF[T.Any]) -> T.Any:  #87 (line in Coconut source)
        """
    runApF :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApF f g b -> h b
    """  #87 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(nat: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], x: ApF[T.Any]) -> None:  #87 (line in Coconut source)
        if _coconut.isinstance(x, Pure) or _coconut.isinstance(x, Ap):  #87 (line in Coconut source)
            pass  #87 (line in Coconut source)
        else:  #87 (line in Coconut source)
            _coconut.match_must_be_total(x)  #87 (line in Coconut source)

else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('3 nat, outer, x', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "outer": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'ApF[T.Any]', "return": 'T.Any'})  #90 (line in Coconut source)
    def runApF(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    runApF :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApF f g b -> h b
    """  #87 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_3:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                x = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 3:  #92 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Pure):  #92 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Pure and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Pure, 'Pure', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_3 = True  #92 (line in Coconut source)
            if _coconut_match_check_3:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #92 (line in Coconut source)

        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #93 (line in Coconut source)
                nat = _coconut_sentinel  #93 (line in Coconut source)
                outer = _coconut_sentinel  #93 (line in Coconut source)
                fx = _coconut_sentinel  #93 (line in Coconut source)
                rest = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("nat" not in _coconut_match_kwargs) and ("outer" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Ap):  #93 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Ap and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Ap, 'Ap', 2)  #93 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_21[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #93 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #93 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #93 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #93 (line in Coconut source)

                return _coconut_tail_call_of((ap))(fmap((lambda x: lambda f: f(x)), nat(fx)), runApT(nat, outer, rest))  #93 (line in Coconut source)



        if _coconut_match_check_3 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runApF:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def runApT_(func: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> T.Any:  #96 (line in Coconut source)
    """
    runApT_ :: (Functor g, Monoid m) => (forall a. f a -> m) -> (g m -> m) -> ApT f g b -> m
    -- combines what func says about each instruction, without running it
    """  #100 (line in Coconut source)
    _coconut_where_said_0 = lambda x: ((asTypeOf)(x, Const(mempty))).getConst  #102 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_said_0)(runApT(_coconut_base_compose(func, (Const, 0, False)), (lambda gx: Const(outer(fmap(_coconut_where_said_0, gx)))), m))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApT_)  #96 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def hoistApT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> ApT[T.Any]:  #105 (line in Coconut source)
    """
    hoistApT :: Functor g => (forall a. f a -> f' a) -> ApT f g b -> ApT f' g b
    -- translates every instruction with nat
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(_over_steps)(nat, ident, m)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistApT)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def transApT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> ApT[T.Any]:  #113 (line in Coconut source)
    """
    transApT :: Functor g => (forall a. g a -> g' a) -> ApT f g b -> ApT f g' b
    -- translates what's around every step with nat
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_over_steps)(ident, nat, m)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transApT)  #113 (line in Coconut source)


def _over_steps(on_step: _coconut.typing.Callable[[T.Any], T.Any], on_outer: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> ApT[T.Any]:  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _coconut_where_on_steps_0(x: ApF[T.Any]) -> ApF[T.Any]:  #123 (line in Coconut source)
        if (isinstance)(x, Ap):  #124 (line in Coconut source)
            return _coconut_tail_call_of(Ap)(on_step(x.fx), _over_steps(on_step, on_outer, x.rest))  #124 (line in Coconut source)
        return x  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_on_steps_0, None, lambda: {"ApF": lambda: ApF, "T": lambda: T})  #123 (line in Coconut source)


    _coconut_where_steps_0 = fmap(_coconut_where_on_steps_0, m.getApT)  #126 (line in Coconut source)


    return ApT(_coconut_where_steps_0 if (isinstance)(_coconut_where_steps_0, _PurePlaceholder) else on_outer(_coconut_where_steps_0))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_steps)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def joinApT(m: ApT[T.Any]) -> T.Any:  #129 (line in Coconut source)
    """
    joinApT :: Monad m => ApT f m a -> m (Ap f a)
    -- runs what's around the steps, leaving a plain free applicative
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m.getApT, _join_step)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinApT)  #129 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _join_step(x: ApF[T.Any]) -> T.Any:  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(x: ApF[T.Any]) -> None:  #137 (line in Coconut source)
        if _coconut.isinstance(x, Pure) or _coconut.isinstance(x, Ap):  #137 (line in Coconut source)
            pass  #137 (line in Coconut source)
        else:  #137 (line in Coconut source)
            _coconut.match_must_be_total(x)  #137 (line in Coconut source)

else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ApF[T.Any]', "return": 'T.Any'})  #138 (line in Coconut source)
    def _join_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not _coconut_match_check_4:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #139 (line in Coconut source)
                x = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Pure):  #139 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Pure and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Pure, 'Pure', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_FreeAp.__pure__(x))  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #140 (line in Coconut source)
                fx = _coconut_sentinel  #140 (line in Coconut source)
                rest = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Ap):  #140 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Ap and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Ap, 'Ap', 2)  #140 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_25[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #140 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #140 (line in Coconut source)

                return _coconut_tail_call_of(fmap)((lambda f: (ap)(fmap((lambda x: lambda g: g(x)), liftAp(fx)), f)), joinApT(rest))  #140 (line in Coconut source)



        if _coconut_match_check_4 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join_step:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




__all__ = [  #143 (line in Coconut source)
    "ApT", "ApF", "Pure", "Ap", "liftApT", "liftApO", "runApT", "runApF", "runApT_", "hoistApT", "transApT", "joinApT"]  #144 (line in Coconut source)
