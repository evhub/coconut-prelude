#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5dfedbf0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Linear/Affine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Affine: points, as opposed to vectors. The difference between two points is a
vector, and a point plus a vector is another point, but there's no sum of two points.

    P(V2(3, 4)) .-. P(V2(1, 1)) == V2(2, 3)
    P(V2(1, 1)) .+^ V2(2, 3) == P(V2(3, 4))

Another type's points define `__apart__`, the vector to one from another one, and
`__moved__`.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.foldable import traverse  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.newtype import Wrapper  #17 (line in Coconut source)
from prelude.base.num import sqrt  #18 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #19 (line in Coconut source)
from prelude.Linear.Metric import quadrance  #20 (line in Coconut source)
from prelude.Linear.Vector import liftU2  #21 (line in Coconut source)
from prelude.Linear.Vector import negated  #21 (line in Coconut source)
from prelude.Linear.Vector import zero  #21 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2b_U5e  #22 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2d_U5e  #22 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("unP", 'T.Any')]), Wrapper):  #25 (line in Coconut source)
    """
    newtype Point f a = P {unP :: f a}
    -- the point that's at a vector from the origin; _x and the like work on it too
    """  #29 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('unP',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        unP: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unP,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Point:  #31 (line in Coconut source)
        return Point(fmap(func, self.unP))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unP)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #35 (line in Coconut source)
            Point, traverse(func, self.unP))  #36 (line in Coconut source)


    def __liftU2__(  #39 (line in Coconut source)
        self,  #40 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #41 (line in Coconut source)
        other: Point) -> Point:  #42 (line in Coconut source)
        return Point(liftU2(func, self.unP, other.unP))  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #45 (line in Coconut source)
        return _coconut_tail_call_of(self.unP.__indexRep__)(position)  #45 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Point:  #47 (line in Coconut source)
        return Point(  #47 (line in Coconut source)
            self.unP.__tabulate__(func))  #48 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def _component(self, name: str) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(self.unP._component)(name)  #51 (line in Coconut source)


    def _with_component(self, name: str, x: T.Any) -> Point:  #53 (line in Coconut source)
        return Point(  #53 (line in Coconut source)
            self.unP._with_component(name, x))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return f"P({self.unP!r})"  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unP',))  #57 (line in Coconut source)

P = Point  #60 (line in Coconut source)

unP = ((lambda _coconut_obj: _coconut_obj.unP) if TYPE_CHECKING else _coconut.operator.attrgetter("unP"))  #62 (line in Coconut source)

_Point = iso(P, unP)  #64 (line in Coconut source)




if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _apart(p: T.Any, q: T.Any) -> T.Any:  #72 (line in Coconut source)

        _coconut_case_item_0 = p  #74 (line in Coconut source)
        _coconut_case_item_1 = q  #74 (line in Coconut source)
        if _coconut.bool():  #74 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Point)  #74 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Point)  #74 (line in Coconut source)
            _coconut_case_u_0 = _coconut_case_item_0.unP  #74 (line in Coconut source)
            _coconut_case_v_0 = _coconut_case_item_1.unP  #74 (line in Coconut source)
            return (_coconut_op_U5e_U2d_U5e)(_coconut_case_u_0, _coconut_case_v_0)  #74 (line in Coconut source)
        _coconut_case_item_2 = p  #75 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            _coconut_case_p_0 = _coconut_sentinel  #75 (line in Coconut source)
            return method(_coconut_case_p_0, "__apart__")(q)  #75 (line in Coconut source)
        _coconut_case_u_1 = _coconut_case_v_1 = _coconut_sentinel  #76 (line in Coconut source)
        return (_coconut_op_U5e_U2d_U5e)(_coconut_case_u_1, _coconut_case_v_1)  #76 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 p, q', {"p": 'T.Any', "q": 'T.Any', "return": 'T.Any'})  #72 (line in Coconut source)
    def _apart(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2:  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #74 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Point)) and (_coconut.isinstance(_coconut_match_temp_1, Point)):  #74 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Point, 'Point', 1)  #74 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, Point, 'Point', 1)  #74 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #74 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                u = _coconut_match_set_name_u  #74 (line in Coconut source)
                v = _coconut_match_set_name_v  #74 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2d_U5e))(u, v)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("q" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #75 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("q")  #75 (line in Coconut source)
                if (defines)(_coconut_match_temp_4, "__apart__"):  #75 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #75 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_5  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                p = _coconut_match_set_name_p  #75 (line in Coconut source)
                q = _coconut_match_set_name_q  #75 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__apart__"))(q)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #76 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #76 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_6  #76 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_7  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                u = _coconut_match_set_name_u  #76 (line in Coconut source)
                v = _coconut_match_set_name_v  #76 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2d_U5e))(u, v)  #76 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apart', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _moved(p: T.Any, v: T.Any) -> T.Any:  #79 (line in Coconut source)

        if _coconut.isinstance(p, Point):  #81 (line in Coconut source)
            _coconut_case_u_2 = p.unP  #81 (line in Coconut source)
            return Point((_coconut_op_U5e_U2b_U5e)(_coconut_case_u_2, v))  #81 (line in Coconut source)
        _coconut_case_item_3 = p  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_p_1 = _coconut_sentinel  #82 (line in Coconut source)
            return method(_coconut_case_p_1, "__moved__")(v)  #82 (line in Coconut source)
        _coconut_case_u_3 = _coconut_sentinel  #83 (line in Coconut source)
        return (_coconut_op_U5e_U2b_U5e)(_coconut_case_u_3, v)  #83 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 p, v', {"p": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #79 (line in Coconut source)
    def _moved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Point):  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Point, 'Point', 1)  #81 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #81 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_10[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                u = _coconut_match_set_name_u  #81 (line in Coconut source)
                v = _coconut_match_set_name_v  #81 (line in Coconut source)

                return Point((_coconut_op_U5e_U2b_U5e)(u, v))  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #82 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #82 (line in Coconut source)
                if (defines)(_coconut_match_temp_11, "__moved__"):  #82 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_11  #82 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_12  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                p = _coconut_match_set_name_p  #82 (line in Coconut source)
                v = _coconut_match_set_name_v  #82 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__moved__"))(v)  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #83 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #83 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_13  #83 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_14  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                u = _coconut_match_set_name_u  #83 (line in Coconut source)
                v = _coconut_match_set_name_v  #83 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U5e_U2b_U5e))(u, v)  #83 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _moved', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




@_coconut_tco  #86 (line in Coconut source)
def _coconut_op_U2e_U2d_U2e(p: T.Any, q: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    (.-.) :: (Affine p, Num a) => p a -> p a -> Diff p a
    -- the vector from q to p. A vector is a point too, for these.
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_apart)(p, q)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U2e)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _coconut_op_U2e_U2b_U5e(p: T.Any, v: T.Any) -> T.Any:  #94 (line in Coconut source)
    """
    (.+^) :: (Affine p, Num a) => p a -> Diff p a -> p a
    -- p, moved by v
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(p, v)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2b_U5e)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _coconut_op_U2e_U2d_U5e(p: T.Any, v: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    (.-^) :: (Affine p, Num a) => p a -> Diff p a -> p a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(p, negated(v))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U5e)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def qdA(p: T.Any, q: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    qdA :: (Affine p, Foldable (Diff p), Num a) => p a -> p a -> a
    -- the square of the distance between two points
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(quadrance)((_coconut_op_U2e_U2d_U2e)(p, q))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qdA)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def distanceA(p: T.Any, q: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    distanceA :: (Floating a, Foldable (Diff p), Affine p) => p a -> p a -> a
    -- the distance between two points
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(qdA(p, q))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distanceA)  #117 (line in Coconut source)


def origin(like: T.Any) -> Point:  #125 (line in Coconut source)
    """
    origin :: (Additive f, Num a) => Point f a
    -- the origin of the space of vectors like another one, or of a type: origin(V2)
    """  #129 (line in Coconut source)
    return Point(zero(like))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def relative(p: Point) -> T.Any:  #133 (line in Coconut source)
    """
    relative :: (Additive f, Num a) => Point f a -> Iso' (Point f a) (f a)
    -- the optic of a point as the vector to it from p
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(iso)((lambda q: (_coconut_op_U2e_U2d_U2e)(q, p)), (lambda v: (_coconut_op_U2e_U2b_U5e)(p, v)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #133 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "_Point",  #142 (line in Coconut source)
    "Point",  #143 (line in Coconut source)
    "P",  #144 (line in Coconut source)
    "unP",  #145 (line in Coconut source)
    "qdA",  #146 (line in Coconut source)
    "distanceA",  #147 (line in Coconut source)
    "origin",  #148 (line in Coconut source)
    "relative", "_coconut_op_U2e_U2d_U2e", "_coconut_op_U2e_U2b_U5e", "_coconut_op_U2e_U2d_U5e"]  #149 (line in Coconut source)
