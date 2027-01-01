#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5149a6c4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Linear/Affine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Affine: points, as opposed to vectors. The difference between two points is a
vector, and a point plus a vector is another point, but there's no sum of two points.

    P(V2(3, 4)) .-. P(V2(1, 1)) == V2(2, 3)
    P(V2(1, 1)) .+^ V2(2, 3) == P(V2(3, 4))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.foldable import toList  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.newtype import Wrapper  #13 (line in Coconut source)
from prelude.base.num import sqrt  #14 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #15 (line in Coconut source)
from prelude.Linear.Metric import quadrance  #16 (line in Coconut source)
from prelude.Linear.Vector import liftU2  #17 (line in Coconut source)
from prelude.Linear.Vector import negated  #17 (line in Coconut source)
from prelude.Linear.Vector import zero  #17 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2b_U5e  #18 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2d_U5e  #18 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("unP", 'T.Any')]), Wrapper):  #21 (line in Coconut source)
    """
    newtype Point f a = P {unP :: f a}
    -- the point that's at a vector from the origin; _x and the like work on it too
    """  #25 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('unP',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        unP: T.Any  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unP,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Point:  #27 (line in Coconut source)
        return Point(fmap(func, self.unP))  #27 (line in Coconut source)


    @_coconut_tco  #29 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unP)  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #31 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #31 (line in Coconut source)
            Point, traverse(func, self.unP))  #32 (line in Coconut source)


    def __liftU2__(  #35 (line in Coconut source)
        self,  #36 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #37 (line in Coconut source)
        other: Point) -> Point:  #38 (line in Coconut source)
        return Point(liftU2(func, self.unP, other.unP))  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.unP.__indexRep__)(position)  #41 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Point:  #43 (line in Coconut source)
        return Point(  #43 (line in Coconut source)
            self.unP.__tabulate__(func))  #44 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def _component(self, name: str) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.unP._component)(name)  #47 (line in Coconut source)


    def _with_component(self, name: str, x: T.Any) -> Point:  #49 (line in Coconut source)
        return Point(  #49 (line in Coconut source)
            self.unP._with_component(name, x))  #50 (line in Coconut source)


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return f"P({self.unP!r})"  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unP',))  #53 (line in Coconut source)

P = Point  #56 (line in Coconut source)

unP = ((lambda _coconut_obj: _coconut_obj.unP) if TYPE_CHECKING else _coconut.operator.attrgetter("unP"))  #58 (line in Coconut source)

_Point = iso(P, unP)  #60 (line in Coconut source)




if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _apart(p: T.Any, q: T.Any) -> T.Any:  #68 (line in Coconut source)

        _coconut_case_item_0 = p  #70 (line in Coconut source)
        _coconut_case_item_1 = q  #70 (line in Coconut source)
        if _coconut.bool():  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Point)  #70 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Point)  #70 (line in Coconut source)
            _coconut_case_u_0 = _coconut_case_item_0.unP  #70 (line in Coconut source)
            _coconut_case_v_0 = _coconut_case_item_1.unP  #70 (line in Coconut source)
            return (_coconut_op_U5e_U2d_U5e)(_coconut_case_u_0, _coconut_case_v_0)  #70 (line in Coconut source)
        _coconut_case_u_1 = p  #71 (line in Coconut source)
        _coconut_case_v_1 = q  #71 (line in Coconut source)
        return (_coconut_op_U5e_U2d_U5e)(_coconut_case_u_1, _coconut_case_v_1)  #71 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('2 p, q', {"p": 'T.Any', "q": 'T.Any', "return": 'T.Any'})  #68 (line in Coconut source)
    def _apart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2:  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #70 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Point)) and (_coconut.isinstance(_coconut_match_temp_1, Point)):  #70 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Point, 'Point', 1)  #70 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, Point, 'Point', 1)  #70 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #70 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                u = _coconut_match_set_name_u  #70 (line in Coconut source)
                v = _coconut_match_set_name_v  #70 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2d_U5e))(u, v)  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #71 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #71 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_4  #71 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_5  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                u = _coconut_match_set_name_u  #71 (line in Coconut source)
                v = _coconut_match_set_name_v  #71 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2d_U5e))(u, v)  #71 (line in Coconut source)



        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apart', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _moved(p: T.Any, v: T.Any) -> T.Any:  #74 (line in Coconut source)

        if _coconut.isinstance(p, Point):  #76 (line in Coconut source)
            _coconut_case_u_2 = p.unP  #76 (line in Coconut source)
            return Point((_coconut_op_U5e_U2b_U5e)(_coconut_case_u_2, v))  #76 (line in Coconut source)
        _coconut_case_u_3 = p  #77 (line in Coconut source)
        return (_coconut_op_U5e_U2b_U5e)(_coconut_case_u_3, v)  #77 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('1 p, v', {"p": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #74 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Point):  #76 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Point, 'Point', 1)  #76 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_7  #76 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_8[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                u = _coconut_match_set_name_u  #76 (line in Coconut source)
                v = _coconut_match_set_name_v  #76 (line in Coconut source)

                return Point((_coconut_op_U5e_U2b_U5e)(u, v))  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #77 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #77 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_9  #77 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_10  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                u = _coconut_match_set_name_u  #77 (line in Coconut source)
                v = _coconut_match_set_name_v  #77 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2b_U5e))(u, v)  #77 (line in Coconut source)



        if _coconut_match_check_1 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _moved', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #80 (line in Coconut source)
def _coconut_op_U2e_U2d_U2e(p: T.Any, q: T.Any) -> T.Any:  #80 (line in Coconut source)
    """
    (.-.) :: (Affine p, Num a) => p a -> p a -> Diff p a
    -- the vector from q to p. A vector is a point too, for these.
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_apart)(p, q)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U2e)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _coconut_op_U2e_U2b_U5e(p: T.Any, v: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    (.+^) :: (Affine p, Num a) => p a -> Diff p a -> p a
    -- p, moved by v
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(p, v)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2b_U5e)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _coconut_op_U2e_U2d_U5e(p: T.Any, v: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    (.-^) :: (Affine p, Num a) => p a -> Diff p a -> p a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(p, negated(v))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U5e)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def qdA(p: T.Any, q: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    qdA :: (Affine p, Foldable (Diff p), Num a) => p a -> p a -> a
    -- the square of the distance between two points
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(quadrance)((_coconut_op_U2e_U2d_U2e)(p, q))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qdA)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def distanceA(p: T.Any, q: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    distanceA :: (Floating a, Foldable (Diff p), Affine p) => p a -> p a -> a
    -- the distance between two points
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(qdA(p, q))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distanceA)  #111 (line in Coconut source)


def origin(like: T.Any) -> Point:  #119 (line in Coconut source)
    """
    origin :: (Additive f, Num a) => Point f a
    -- the origin of the space of vectors like another one, or of a type: origin(V2)
    """  #123 (line in Coconut source)
    return Point(zero(like))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def relative(p: Point) -> T.Any:  #127 (line in Coconut source)
    """
    relative :: (Additive f, Num a) => Point f a -> Iso' (Point f a) (f a)
    -- the optic of a point as the vector to it from p
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(iso)((lambda q: (_coconut_op_U2e_U2d_U2e)(q, p)), (lambda v: (_coconut_op_U2e_U2b_U5e)(p, v)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #127 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "_Point",  #136 (line in Coconut source)
    "Point",  #137 (line in Coconut source)
    "P",  #138 (line in Coconut source)
    "unP",  #139 (line in Coconut source)
    "qdA",  #140 (line in Coconut source)
    "distanceA",  #141 (line in Coconut source)
    "origin",  #142 (line in Coconut source)
    "relative", "_coconut_op_U2e_U2d_U2e", "_coconut_op_U2e_U2b_U5e", "_coconut_op_U2e_U2d_U5e"]  #143 (line in Coconut source)
