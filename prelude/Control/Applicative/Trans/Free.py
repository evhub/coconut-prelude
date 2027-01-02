#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b69fbb2

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.Control.Applicative.Free import Ap as _FreeAp  #21 (line in Coconut source)
from prelude.Control.Applicative.Free import liftAp  #22 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ApF: 'ApF[_coconut.typing.Any]'  #26 (line in Coconut source)
class _coconut_union_ApF(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data ApF f g a = Pure a | Ap (f x) (ApT f g (x -> a))
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ApF[_coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ApF[_coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Ap')  #26 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ApF[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #34 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Ap):  #34 (line in Coconut source)
                    pass  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #34 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #36 (line in Coconut source)
                x = self.x  #36 (line in Coconut source)
                return Pure(func(x))  #36 (line in Coconut source)
            if _coconut.isinstance(self, Ap):  #37 (line in Coconut source)
                fx = self.fx  #37 (line in Coconut source)
                rest = self.rest  #37 (line in Coconut source)
                return Ap(fx, rest.__fmap__(lambda f: _coconut_base_compose(f, (func, 0, False))))  #37 (line in Coconut source)


            raise _coconut.NotImplementedError  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'ApF[T.Any]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return Pure(func(x))  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Ap):  #37 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Ap and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Ap, 'Ap', 2)  #37 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #37 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_5[0]  #37 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #37 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #37 (line in Coconut source)
                    func = _coconut_match_set_name_func  #37 (line in Coconut source)

                    return Ap(fx, rest.__fmap__(lambda f: _coconut_base_compose(f, (func, 0, False))))  #37 (line in Coconut source)



            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ApF = _coconut.class_named(_coconut_py_str('ApF'))(_coconut_union_ApF)  #26 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('x',)  #30 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Pure(_coconut.NamedTuple("Pure", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Pure(_coconut_union_ApF[_coconut_typevar_A_0], _coconut_data_fields_Pure[_coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('x',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        x: _coconut_typevar_A_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.Tuple['T.Any', 'ApT[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('fx', 'rest')  #31 (line in Coconut source)
        def __new__(cls, fx: 'T.Any', rest: 'ApT[T.Any]') -> 'Ap[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def fx(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def rest(self) -> 'ApT[T.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.NamedTuple("Ap", [("fx", 'T.Any'), ("rest", 'ApT[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Ap(_coconut_union_ApF[_coconut_typevar_A_0], _coconut_data_fields_Ap[_coconut_typevar_A_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('fx', 'rest')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        fx: T.Any  #31 (line in Coconut source)
        rest: ApT[T.Any]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx, rest,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx', 'rest'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    ApF: _coconut.typing.TypeAlias = _coconut.typing.Union[Pure[_coconut_typevar_A_0], Ap[_coconut_typevar_A_0]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_ApF.__union_variants__ = (Pure, Ap)  #26 (line in Coconut source)
    _coconut_union_ApF.__union__ = _coconut_union_ApF  #26 (line in Coconut source)
    ApF = _coconut_union_ApF  #26 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_ApT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #40 (line in Coconut source)
        __match_args__ = ('getApT',)  #40 (line in Coconut source)
        def __new__(cls, getApT: 'T.Any') -> 'ApT[_coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def getApT(self) -> 'T.Any':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_ApT(_coconut.NamedTuple("ApT", [("getApT", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class ApT(_coconut_data_fields_ApT[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #40 (line in Coconut source)
    """
    newtype ApT f g a = ApT {getApT :: g (ApF f g a)}
    -- build one from liftApT, liftApO, pure, fmap, and ap (and alt, if g has it)
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('getApT',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        getApT: T.Any  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getApT,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ApT[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return ApT(pure(Pure(x)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __empty__() -> ApT[T.Any]:  #49 (line in Coconut source)
        return ApT(empty)  #49 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> ApT[_coconut_typevar_B_1]:  #51 (line in Coconut source)
        return ApT(  #51 (line in Coconut source)
            fmap(lambda x: x.__fmap__(func), self.getApT))  #52 (line in Coconut source)


    def __ap__(self, other: T.Any) -> ApT[T.Any]:  #55 (line in Coconut source)
        return ApT(  #55 (line in Coconut source)
            liftA2(_apply, self.getApT, ((asTypeOf)(other, self)).getApT))  #56 (line in Coconut source)


    def __alt__(  #59 (line in Coconut source)
        self, other:  #60 (line in Coconut source)
        ApT[_coconut_typevar_B_2]) -> ApT[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #59 (line in Coconut source)
        return ApT(  #59 (line in Coconut source)
            (alt)(self.getApT, other.getApT))  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getApT',))  #59 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _apply(func: ApF[T.Any], x: ApF[T.Any]) -> ApF[T.Any]:  #64 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #64 (line in Coconut source)
            if _coconut.isinstance(func, Pure) or _coconut.isinstance(func, Ap):  #64 (line in Coconut source)
                pass  #64 (line in Coconut source)
            else:  #64 (line in Coconut source)
                _coconut.match_unhandled(func)  #64 (line in Coconut source)
                if _coconut.isinstance(x, Pure):  #64 (line in Coconut source)
                    pass  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #64 (line in Coconut source)
        if _coconut.isinstance(func, Pure):  #66 (line in Coconut source)
            _coconut_case_func_0 = func.x  #66 (line in Coconut source)
            return x.__fmap__(_coconut_case_func_0)  #66 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #67 (line in Coconut source)
            _coconut_case_x_0 = x.x  #67 (line in Coconut source)
            return func.__fmap__(lambda f: f(_coconut_case_x_0))  #67 (line in Coconut source)
        if _coconut.isinstance(func, Ap):  #68 (line in Coconut source)
            fx = func.fx  #68 (line in Coconut source)
            rest = func.rest  #68 (line in Coconut source)
            return Ap(  #68 (line in Coconut source)
                fx, rest.__fmap__(lambda f: lambda y: lambda z: f(z)(y)).__ap__(ApT(pure(x))))  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": 'ApF[T.Any]', "x": 'ApF[T.Any]', "return": 'ApF[T.Any]'})  #64 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #66 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Pure):  #66 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Pure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #66 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                func = _coconut_match_set_name_func  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)

                return _coconut_tail_call_of(x.__fmap__)(func)  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Pure):  #67 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Pure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Pure, 'Pure', 1)  #67 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                func = _coconut_match_set_name_func  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of(func.__fmap__)(lambda f: f(x))  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Ap):  #68 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Ap and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, Ap, 'Ap', 2)  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #68 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_13[0]  #68 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_13[1]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #68 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return Ap(  #68 (line in Coconut source)
                    fx, rest.__fmap__(lambda f: lambda y: lambda z: f(z)(y)).__ap__(ApT(pure(x))))  #69 (line in Coconut source)



        if _coconut_match_check_1 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




def liftApT(fx: T.Any) -> ApT[T.Any]:  #73 (line in Coconut source)
    """
    liftApT :: Applicative g => f a -> ApT f g a
    -- the program of the one instruction fx
    """  #77 (line in Coconut source)
    return ApT(pure(Ap(fx, ApT.__pure__(ident))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftApT)  #73 (line in Coconut source)


def liftApO(gx: T.Any) -> ApT[T.Any]:  #81 (line in Coconut source)
    """
    liftApO :: Functor g => g a -> ApT f g a
    -- a program with no instructions, from g
    """  #85 (line in Coconut source)
    return ApT(fmap(Pure, gx))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftApO)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def runApT(nat: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> T.Any:  #89 (line in Coconut source)
    """
    runApT :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApT f g b -> h b
    -- interprets each instruction with nat, and what's around each step with
    --  outer
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_run_outer)(outer, fmap(_coconut_partial(runApF, nat, outer), m.getApT))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApT)  #89 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _run_outer(outer: _coconut.typing.Callable[[T.Any], T.Any], gx: T.Any) -> T.Any:  #98 (line in Coconut source)
        """outer(gx), which is x if it's a g with nothing to it."""  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut.isinstance(gx, _PurePlaceholder):  #101 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(_PurePlaceholder)(gx))[0]  #101 (line in Coconut source)
            return x  #101 (line in Coconut source)
        return outer(gx)  #102 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 outer, gx', {"outer": '_coconut.typing.Callable[[T.Any], T.Any]', "gx": 'T.Any', "return": 'T.Any'})  #98 (line in Coconut source)
    def _run_outer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """outer(gx), which is x if it's a g with nothing to it."""  #98 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_2:  #101 (line in Coconut source)
            if _coconut_match_args_len == 2:  #101 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _PurePlaceholder if TYPE_CHECKING or _coconut_type(_PurePlaceholder) is _coconut_type else _coconut_checkable(_PurePlaceholder)):  #101 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_2 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #101 (line in Coconut source)
                        _coconut_match_check_2 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, _PurePlaceholder, '_PurePlaceholder', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return x  #101 (line in Coconut source)

        if not _coconut_match_check_2:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("outer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("gx" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("outer")  #102 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("gx")  #102 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_temp_16  #102 (line in Coconut source)
                _coconut_match_set_name_gx = _coconut_match_temp_17  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_2 = True  #102 (line in Coconut source)
            if _coconut_match_check_2:  #102 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #102 (line in Coconut source)
                gx = _coconut_match_set_name_gx  #102 (line in Coconut source)

                return _coconut_tail_call_of(outer)(gx)  #102 (line in Coconut source)



        if not _coconut_match_check_2:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_outer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def runApF(nat: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], x: ApF[T.Any]) -> T.Any:  #105 (line in Coconut source)
        """
    runApF :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApF f g b -> h b
    """  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(x, Pure) or _coconut.isinstance(x, Ap):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(x)  #105 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #110 (line in Coconut source)
            _coconut_case_x_1 = x.x  #110 (line in Coconut source)
            return pure(_coconut_case_x_1)  #110 (line in Coconut source)
        if _coconut.isinstance(x, Ap):  #111 (line in Coconut source)
            fx = x.fx  #111 (line in Coconut source)
            rest = x.rest  #111 (line in Coconut source)
            return (ap)(fmap((lambda x: lambda f: f(x)), nat(fx)), runApT(  #111 (line in Coconut source)
                nat, outer, rest))  #112 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('3 nat, outer, x', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "outer": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'ApF[T.Any]', "return": 'T.Any'})  #105 (line in Coconut source)
    def runApF(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    runApF :: (Applicative h, Functor g) => (forall a. f a -> h a) -> (forall a. g (h a) -> h a) -> ApF f g b -> h b
    """  #105 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_3:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3:  #110 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Pure):  #110 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Pure and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Pure, 'Pure', 1)  #110 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_3 = True  #110 (line in Coconut source)
            if _coconut_match_check_3:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #110 (line in Coconut source)

        if not _coconut_match_check_3:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("nat" not in _coconut_match_kwargs) and ("outer" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_set_name_outer = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Ap):  #111 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Ap and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Ap, 'Ap', 2)  #111 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_21[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_3 = True  #111 (line in Coconut source)
            if _coconut_match_check_3:  #111 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #111 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #111 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #111 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #111 (line in Coconut source)

                return _coconut_tail_call_of((ap))(fmap((lambda x: lambda f: f(x)), nat(fx)), runApT(  #111 (line in Coconut source)
                    nat, outer, rest))  #112 (line in Coconut source)



        if _coconut_match_check_3 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runApF', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




@_coconut_tco  #116 (line in Coconut source)
def runApT_(func: _coconut.typing.Callable[[T.Any], T.Any], outer: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> T.Any:  #116 (line in Coconut source)
    """
    runApT_ :: (Functor g, Monoid m) => (forall a. f a -> m) -> (g m -> m) -> ApT f g b -> m
    -- combines what func says about each instruction, without running it
    """  #120 (line in Coconut source)
    _coconut_where_said_0 = lambda x: ((asTypeOf)(x, Const(mempty))).getConst  #122 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_said_0)(runApT(_coconut_base_compose(func, (Const, 0, False)), (lambda gx: Const(outer(fmap(_coconut_where_said_0, gx)))), m))  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runApT_)  #116 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def hoistApT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> ApT[T.Any]:  #125 (line in Coconut source)
    """
    hoistApT :: Functor g => (forall a. f a -> f' a) -> ApT f g b -> ApT f' g b
    -- translates every instruction with nat
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_over_steps)(nat, ident, m)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistApT)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def transApT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: ApT[T.Any]) -> ApT[T.Any]:  #133 (line in Coconut source)
    """
    transApT :: Functor g => (forall a. g a -> g' a) -> ApT f g b -> ApT f g' b
    -- translates what's around every step with nat
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_over_steps)(ident, nat, m)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transApT)  #133 (line in Coconut source)


def _over_steps(  #141 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any], T.Any],  #142 (line in Coconut source)
    on_outer: _coconut.typing.Callable[[T.Any], T.Any],  #143 (line in Coconut source)
    m: ApT[T.Any]  #144 (line in Coconut source)
    ) -> ApT[T.Any]:  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _coconut_where_on_steps_0(x: ApF[T.Any]) -> ApF[T.Any]:  #146 (line in Coconut source)
        if (_coconut.isinstance)(x, Ap):  #148 (line in Coconut source)
            return _coconut_tail_call_of(Ap)(on_step(x.fx), _over_steps(on_step, on_outer, x.rest))  #148 (line in Coconut source)
        return x  #148 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_on_steps_0, None, lambda: {"ApF": lambda: ApF, "T": lambda: T})  #147 (line in Coconut source)


    _coconut_where_steps_0 = fmap(_coconut_where_on_steps_0, m.getApT)  #153 (line in Coconut source)


    return ApT(_coconut_where_steps_0 if (isinstance)(_coconut_where_steps_0, _PurePlaceholder) else on_outer(_coconut_where_steps_0))  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_steps)  #141 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def joinApT(m: ApT[T.Any]) -> T.Any:  #156 (line in Coconut source)
    """
    joinApT :: Monad m => ApT f m a -> m (Ap f a)
    -- runs what's around the steps, leaving a plain free applicative
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m.getApT, _join_step)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinApT)  #156 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def _join_step(x: ApF[T.Any]) -> T.Any:  #164 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #164 (line in Coconut source)
            if _coconut.isinstance(x, Pure) or _coconut.isinstance(x, Ap):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(x)  #164 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #166 (line in Coconut source)
            _coconut_case_x_2 = x.x  #166 (line in Coconut source)
            return pure(_FreeAp.__pure__(_coconut_case_x_2))  #166 (line in Coconut source)
        if _coconut.isinstance(x, Ap):  #168 (line in Coconut source)
            fx = x.fx  #167 (line in Coconut source)
            rest = x.rest  #167 (line in Coconut source)
            return fmap(  #167 (line in Coconut source)
                (lambda f: (ap)(fmap((lambda x: lambda g: g(x)), liftAp(fx)), f)), joinApT(rest))  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'ApF[T.Any]', "return": 'T.Any'})  #164 (line in Coconut source)
    def _join_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_4:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Pure):  #166 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Pure and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Pure, 'Pure', 1)  #166 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
            if _coconut_match_check_4:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_FreeAp.__pure__(x))  #166 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Ap):  #167 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Ap and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Ap, 'Ap', 2)  #167 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_25[0]  #167 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #167 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #167 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(  #167 (line in Coconut source)
                    (lambda f: (ap)(fmap((lambda x: lambda g: g(x)), liftAp(fx)), f)), joinApT(rest))  #168 (line in Coconut source)



        if _coconut_match_check_4 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join_step', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




__all__ = [  #172 (line in Coconut source)
    "ApT",  #173 (line in Coconut source)
    "ApF",  #174 (line in Coconut source)
    "Pure",  #175 (line in Coconut source)
    "Ap",  #176 (line in Coconut source)
    "liftApT",  #177 (line in Coconut source)
    "liftApO",  #178 (line in Coconut source)
    "runApT",  #179 (line in Coconut source)
    "runApF",  #180 (line in Coconut source)
    "runApT_",  #181 (line in Coconut source)
    "hoistApT",  #182 (line in Coconut source)
    "transApT",  #183 (line in Coconut source)
    "joinApT"]  #184 (line in Coconut source)
