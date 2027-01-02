#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92003550

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/Biapplicative.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Biapplicative (the bifunctors package): Bifunctors that can be combined,
like Applicatives with two results.

    (str.upper, (.+1)) <<*>> ("a", 1) == ("A", 2)
    traverseBia(n => divmod(n, 10), [12, 34]) == ([1, 3], [2, 4])

Instances: tuples of two or more components (whose first ones must be
Monoids), Const, Tagged, the types of Data.Bifunctor's modules, and any type
with the methods __biliftA2__(self, f, g, other) and __bipure__(a, b) (static).
bipure(a, b) is a placeholder until it's combined with one of these.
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

from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.instances import noInstance  #18 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #19 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #20 (line in Coconut source)
from prelude.Control.Monad.State import state  #20 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #21 (line in Coconut source)
from prelude.Data.Bifunctor import first  #21 (line in Coconut source)
from prelude.Data.Bifunctor import second  #21 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #22 (line in Coconut source)


class BiPure(_coconut.collections.namedtuple("BiPure", ('a', 'b')), Polymorphic):  #25 (line in Coconut source)
    """bipure(a, b) before it knows what Biapplicative it's in."""  #26 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('a', 'b')  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #28 (line in Coconut source)
        return _coconut_tail_call_of(_bipure_like)(example, self.a, self.b)  #28 (line in Coconut source)


    def __bimap__(  #30 (line in Coconut source)
        self,  #31 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #32 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]) -> BiPure:  #33 (line in Coconut source)
        return BiPure(f(self.a), g(self.b))  #34 (line in Coconut source)


    def __biliftA2__(  #36 (line in Coconut source)
        self,  #37 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #38 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #39 (line in Coconut source)
        other: BiPure  #40 (line in Coconut source)
        ) -> BiPure:  #41 (line in Coconut source)
        return BiPure(f(self.a, other.a), g(self.b, other.b))  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #42 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _bipure_like(example: T.Any, a: T.Any, b: T.Any) -> T.Any:  #45 (line in Coconut source)

        _coconut_case_example_0 = example  #47 (line in Coconut source)
        _coconut_case_a_0 = a  #47 (line in Coconut source)
        _coconut_case_b_0 = b  #47 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__bipure__"):  #51 (line in Coconut source)
            return method(_coconut_case_example_0, "__bipure__")(_coconut_case_a_0, _coconut_case_b_0)  #52 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #53 (line in Coconut source)
        _coconut_case_a_1 = a  #53 (line in Coconut source)
        _coconut_case_b_1 = b  #53 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_example_1):  #57 (line in Coconut source)
            return (*([mempty,] * (len(_coconut_case_example_1) - 2)), _coconut_case_a_1, _coconut_case_b_1)  #58 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Const, _coconut.typing.cast(Const, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #59 (line in Coconut source)
            _coconut_case_example_2 = _coconut_sentinel  #59 (line in Coconut source)
            return Const(a)  #59 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Tagged, _coconut.typing.cast(Tagged, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #60 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_1):  #60 (line in Coconut source)
            _coconut_case_example_3 = _coconut_sentinel  #60 (line in Coconut source)
            return Tagged(b)  #60 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #61 (line in Coconut source)
        return noInstance("Biapplicative", _coconut_case_example_4)  #61 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 example, a, b', {"example": 'T.Any', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #45 (line in Coconut source)
    def _bipure_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #47 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #47 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #47 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1  #47 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                example = _coconut_match_set_name_example  #47 (line in Coconut source)
                a = _coconut_match_set_name_a  #47 (line in Coconut source)
                b = _coconut_match_set_name_b  #47 (line in Coconut source)
                if (defines)(example, "__bipure__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__bipure__"))(a, b)  #52 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #53 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #53 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #53 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4  #53 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                example = _coconut_match_set_name_example  #53 (line in Coconut source)
                a = _coconut_match_set_name_a  #53 (line in Coconut source)
                b = _coconut_match_set_name_b  #53 (line in Coconut source)
                if _is_plain_tuple(example):  #57 (line in Coconut source)

                    return (*([mempty,] * (len(example) - 2)), a, b)  #58 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("example" not in _coconut_match_kwargs) and ("a" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Const):  #59 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[1]  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                example = _coconut_match_set_name_example  #59 (line in Coconut source)
                a = _coconut_match_set_name_a  #59 (line in Coconut source)

                return _coconut_tail_call_of(Const)(a)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("example" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Tagged):  #60 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #60 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                example = _coconut_match_set_name_example  #60 (line in Coconut source)
                b = _coconut_match_set_name_b  #60 (line in Coconut source)

                return _coconut_tail_call_of(Tagged)(b)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("example" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_args[0]  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                example = _coconut_match_set_name_example  #61 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Biapplicative", example)  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bipure_like', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




def bipure(a: T.Any, b: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    bipure :: Biapplicative p => a -> b -> p a b
    """  #67 (line in Coconut source)
    return BiPure(a, b)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bipure)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def biliftA2(  #71 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #72 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #73 (line in Coconut source)
    x: T.Any,  #74 (line in Coconut source)
    y: T.Any  #75 (line in Coconut source)
    ) -> T.Any:  #76 (line in Coconut source)
    """
    biliftA2 :: Biapplicative p => (a -> b -> c) -> (d -> e -> f) -> p a d -> p b e -> p c f
    -- biliftA2((+), max, (1, 2), (3, 4)) == (4, 4)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_biliftA2)(f, g, (asTypeOf)(x, y), (asTypeOf)(y, x))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biliftA2)  #71 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _biliftA2(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #84 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Const, 'Const', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_x_0 = x  #91 (line in Coconut source)
        _coconut_case_y_0 = y  #91 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__biliftA2__"):  #91 (line in Coconut source)
            return method(_coconut_case_x_0, "__biliftA2__")(f, g, _coconut_case_y_0)  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #92 (line in Coconut source)
        _coconut_case_item_0 = x  #92 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((y,)))  #92 (line in Coconut source)
        _coconut_case_item_1 = y  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            _coconut_case_x_1 = init = _coconut_case_a_2 = _coconut_case_b_2 = _coconut_sentinel  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 2  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 2  #92 (line in Coconut source)
            _coconut_case_c_0 = _coconut_case_item_1[-2]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            _coconut_case_d_0 = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            other = _coconut.list(_coconut_case_item_1)[0:-2]  #92 (line in Coconut source)
            if _is_plain_tuple(_coconut_case_x_1):  #92 (line in Coconut source)
                return (*map(mappend, init, other), f(_coconut_case_a_2, _coconut_case_c_0), g(_coconut_case_b_2, _coconut_case_d_0))  #93 (line in Coconut source)
        _coconut_case_item_2 = x  #94 (line in Coconut source)
        _coconut_case_item_3 = y  #94 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_a_3 = _coconut_sentinel  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Const)  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Const)  #94 (line in Coconut source)
            _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(Const)(_coconut_case_item_3))[0]  #94 (line in Coconut source)
            return Const(f(_coconut_case_a_3, _coconut_case_c_1))  #94 (line in Coconut source)
        _coconut_case_item_4 = x  #95 (line in Coconut source)
        _coconut_case_item_5 = y  #95 (line in Coconut source)
        if _coconut.bool():  #95 (line in Coconut source)
            _coconut_case_b_3 = _coconut_sentinel  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Tagged)  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Tagged)  #95 (line in Coconut source)
            _coconut_case_d_1 = _coconut.data_fields_tuple(_coconut.fields_of(Tagged)(_coconut_case_item_5))[0]  #95 (line in Coconut source)
            return Tagged(g(_coconut_case_b_3, _coconut_case_d_1))  #95 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #96 (line in Coconut source)
        return noInstance("Biapplicative", _coconut_case_x_2)  #96 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 f, g, x, y', {"f": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #84 (line in Coconut source)
    def _biliftA2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #84 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #91 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #91 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_7  #91 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_8  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #91 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                f = _coconut_match_set_name_f  #91 (line in Coconut source)
                g = _coconut_match_set_name_g  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)
                if not TYPE_CHECKING:  #91 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #91 (line in Coconut source)
                if (defines)(x, "__biliftA2__"):  #91 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #91 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #91 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__biliftA2__"))(f, g, y)  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_1 = False  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("f" not in _coconut_match_kwargs) and ("g" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0))) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[3]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0))):  #92 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[1]  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[2]  #92 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[2]), _coconut_match_args[2])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #92 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.list(_coconut_match_args[3]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[3]) is not _coconut.list else _coconut_match_args[3]  #92 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_11) >= 2) and (_coconut.len(_coconut_match_temp_12) >= 2):  #92 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[-2]  #92 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[-1]  #92 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_12[-2]  #92 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_12[-1]  #92 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[:-2]  #92 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[:-2]  #92 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_13  #92 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_14  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                f = _coconut_match_set_name_f  #92 (line in Coconut source)
                g = _coconut_match_set_name_g  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                a = _coconut_match_set_name_a  #92 (line in Coconut source)
                b = _coconut_match_set_name_b  #92 (line in Coconut source)
                init = _coconut_match_set_name_init  #92 (line in Coconut source)
                c = _coconut_match_set_name_c  #92 (line in Coconut source)
                d = _coconut_match_set_name_d  #92 (line in Coconut source)
                other = _coconut_match_set_name_other  #92 (line in Coconut source)
                if not TYPE_CHECKING:  #92 (line in Coconut source)
                    x, = _coconut_match_iterators_0.give_all(x)  #92 (line in Coconut source)
                if _is_plain_tuple(x):  #92 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #92 (line in Coconut source)
                        x, = _coconut_match_iterators_0.finish((0,), x)  #92 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[3], _coconut.str_like_types))):  #92 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(f, g, (*init, a, b) as x, (*other, c, d) if _is_plain_tuple(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)

                    return (*map(mappend, init, other), f(a, c), g(b, d))  #93 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut_match_check_1 = False  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("f" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #94 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3]  #94 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_15, Const if TYPE_CHECKING or _coconut_type(Const) is _coconut_type else _coconut_checkable(Const))) and (_coconut.isinstance(_coconut_match_temp_16, Const if TYPE_CHECKING or _coconut_type(Const) is _coconut_type else _coconut_checkable(Const))):  #94 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Const, 'Const', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Const, 'Const', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None):  #94 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_17[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_18[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #94 (line in Coconut source)
                        _coconut_match_check_1 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Const, 'Const', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                f = _coconut_match_set_name_f  #94 (line in Coconut source)
                a = _coconut_match_set_name_a  #94 (line in Coconut source)
                c = _coconut_match_set_name_c  #94 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #94 (line in Coconut source)

                return _coconut_tail_call_of(Const)(f(a, c))  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("g" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #95 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #95 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3]  #95 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, Tagged if TYPE_CHECKING or _coconut_type(Tagged) is _coconut_type else _coconut_checkable(Tagged))) and (_coconut.isinstance(_coconut_match_temp_20, Tagged if TYPE_CHECKING or _coconut_type(Tagged) is _coconut_type else _coconut_checkable(Tagged))):  #95 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #95 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_21[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_22[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #95 (line in Coconut source)
                        _coconut_match_check_1 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Tagged, 'Tagged', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                g = _coconut_match_set_name_g  #95 (line in Coconut source)
                b = _coconut_match_set_name_b  #95 (line in Coconut source)
                d = _coconut_match_set_name_d  #95 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #95 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #95 (line in Coconut source)

                return _coconut_tail_call_of(Tagged)(g(b, d))  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[2]  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #96 (line in Coconut source)
                    x, = _coconut_match_iterators_0.finish((0,), x)  #96 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Biapplicative", x)  #96 (line in Coconut source)



        if not _coconut_match_check_1:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _biliftA2', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #84 (line in Coconut source)




@_coconut_tco  #99 (line in Coconut source)
def biap(fs: T.Any, xs: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    (<<*>>) :: Biapplicative p => p (a -> b) (c -> d) -> p a c -> p b d
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)((_coconut_back_pipe), (_coconut_back_pipe), fs, xs)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biap)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def biapFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    (<<**>>) :: Biapplicative p => p a c -> p (a -> b) (c -> d) -> p b d
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)((_coconut_pipe), (_coconut_pipe), xs, fs)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapFlipped)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def biapRight(x: T.Any, y: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    (*>>) :: Biapplicative p => p a b -> p c d -> p c d
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)(lambda _, b: b, lambda _, b: b, x, y)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapRight)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def biapLeft(x: T.Any, y: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    (<<*) :: Biapplicative p => p a b -> p c d -> p a b
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)(lambda a, _: a, lambda a, _: a, x, y)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapLeft)  #120 (line in Coconut source)


_coconut_op_U3c_U3c_U24_U3e_U3e = (_coconut_back_pipe)  #132 (line in Coconut source)
_coconut_op_U3c_U3c_U2a_U3e_U3e = biap  #133 (line in Coconut source)
_coconut_op_U3c_U3c_U2a_U2a_U3e_U3e = biapFlipped  #134 (line in Coconut source)
_coconut_op_U2a_U3e_U3e = biapRight  #135 (line in Coconut source)
_coconut_op_U3c_U3c_U2a = biapLeft  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def biliftA3(  #139 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #140 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #141 (line in Coconut source)
    x: T.Any,  #142 (line in Coconut source)
    y: T.Any,  #143 (line in Coconut source)
    z: T.Any  #144 (line in Coconut source)
    ) -> T.Any:  #145 (line in Coconut source)
    """
    biliftA3 :: Biapplicative w => (a -> b -> c -> d) -> (e -> f -> g -> h) -> w a e -> w b f -> w c g -> w d h
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(biap)(biliftA2((lambda a, b: _coconut_partial(f, a, b)), lambda a, b: _coconut_partial(g, a, b), x, y), z)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biliftA3)  #139 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def traverseBia(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    traverseBia :: (Traversable t, Biapplicative p) => (a -> p b c) -> t a -> p (t b) (t c)
    -- traverseBia(n => divmod(n, 10), [12, 34]) == ([1, 3], [2, 4])
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(traverseBiaWith)((lambda f: _coconut_partial(traverse, f)), func, xs)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBia)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def sequenceBia(xs: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    sequenceBia :: (Traversable t, Biapplicative p) => t (p b c) -> p (t b) (t c)
    -- sequenceBia([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(traverseBia)(ident, xs)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceBia)  #160 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    _Traversal = _coconut.TypeAliasType("_Traversal", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #168 (line in Coconut source)



@_coconut_tco  #171 (line in Coconut source)
def traverseBiaWith(trav: _Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    traverseBiaWith :: Biapplicative p => (forall f x. Applicative f => (a -> f x) -> s -> f (t x)) -> (a -> p b c) -> s -> p (t b) (t c)
    -- traverseBia for a traversal
    """  #175 (line in Coconut source)
    targets = ((asTypeOf)(trav(lambda x: Const([x,]))(s), Const([]))).getConst  #176 (line in Coconut source)
    both = (  #177 (line in Coconut source)
        (_coconut_complex_partial(reduce, {0:  #180 (line in Coconut source)
            _coconut_lambda_partial(biliftA2, lambda xs, x: (*xs, x), lambda xs, x: (*xs, x)), 2: bipure((), ())}, 3, ()))(  #181 (line in Coconut source)
        (map)(func, targets)))  #179 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(_coconut_partial(_refill, trav, s), _coconut_partial(_refill, trav, s), both)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBiaWith)  #171 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _refill(trav: _Traversal, s: T.Any, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #187 (line in Coconut source)
    """s with these values at the traversal's targets."""  #188 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(trav(lambda _: state(lambda i: (xs[i], i + 1)))(s), 0)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #187 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "bipure",  #193 (line in Coconut source)
    "biliftA2",  #194 (line in Coconut source)
    "biliftA3",  #195 (line in Coconut source)
    "biap",  #196 (line in Coconut source)
    "biapFlipped",  #197 (line in Coconut source)
    "biapRight",  #198 (line in Coconut source)
    "biapLeft", "_coconut_op_U3c_U3c_U24_U3e_U3e", "_coconut_op_U3c_U3c_U2a_U3e_U3e", "_coconut_op_U3c_U3c_U2a_U2a_U3e_U3e", "_coconut_op_U2a_U3e_U3e", "_coconut_op_U3c_U3c_U2a",  #199 (line in Coconut source)
    "traverseBia",  #205 (line in Coconut source)
    "sequenceBia",  #206 (line in Coconut source)
    "traverseBiaWith",  #207 (line in Coconut source)
    "bimap",  #208 (line in Coconut source)
    "first",  #209 (line in Coconut source)
    "second"]  #210 (line in Coconut source)
