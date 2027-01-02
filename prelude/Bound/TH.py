#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca0083a4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Bound/TH.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Bound.TH (the bound package): the Monad of a language's terms, from their types.
(Haskell's needs Template Haskell.)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.deriving import _set_attr  #9 (line in Coconut source)
from prelude.base.deriving import constructors_of  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Foldable  #9 (line in Coconut source)
from prelude.base.deriving import Functor  #9 (line in Coconut source)
from prelude.base.deriving import Traversable  #9 (line in Coconut source)
from prelude.base.fields import Constant  #17 (line in Coconut source)
from prelude.base.fields import Element  #17 (line in Coconut source)
from prelude.base.fields import Inside  #17 (line in Coconut source)
from prelude.base.fields import Parts  #17 (line in Coconut source)
from prelude.base.fields import Perhaps  #17 (line in Coconut source)
from prelude.base.fields import Result  #17 (line in Coconut source)
from prelude.base.fields import Shape  #17 (line in Coconut source)
from prelude.base.fields import shapes_of  #17 (line in Coconut source)
from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.Bound.Class import boundBind  #28 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def makeBound(tp: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #31 (line in Coconut source)
    """
    makeBound :: Name -> DecsQ
    -- a decorator that makes a type of terms a Monad, whose variables are the
    --  constructor with only a variable in it, and whose bind substitutes terms
    --  for variables

    It also derives Functor, Foldable, and Traversable, for those that the type
    doesn't have yet. The other constructors can have terms, Scopes of them, and
    lists and tuples of either.
    """  #41 (line in Coconut source)

    # (a union is given to a decorator before it has any constructors, so they're only looked for once they're needed)
    @memoize(1)  #44 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "T": lambda: not TYPE_CHECKING and T, "Shape": lambda: not TYPE_CHECKING and Shape})  #45 (line in Coconut source)
    def variable_and_shapes() -> (_coconut.typing.Tuple[T.Any, T.Dict[T.Any, T.Tuple[Shape, ...]]]):  #45 (line in Coconut source)
        shapes = {con: shapes_of(con) for con in constructors_of(tp)}  #46 (line in Coconut source)
        variables = [con for con, fields in shapes.items() if fields == (Element(),)]  #47 (line in Coconut source)
        if len(variables) != 1:  #48 (line in Coconut source)
            name = getattr(tp, "__name__", tp)  #49 (line in Coconut source)
            raise TypeError(  #50 (line in Coconut source)
                f"makeBound: {name} needs one constructor for its variables, such as data V(name: A)")  #51 (line in Coconut source)
        return variables[0], shapes  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def bound(self: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #55 (line in Coconut source)
        variable, shapes = variable_and_shapes()  #56 (line in Coconut source)
        con = type(self)  #57 (line in Coconut source)
        fields = tuple.__iter__(self)  #58 (line in Coconut source)
        if con is variable:  #60 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(*fields), self)  #60 (line in Coconut source)
        return _coconut_tail_call_of(con)(*map(lambda shape, x: _bind_in(shape, func, x), shapes[con], fields))  #61 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #55 (line in Coconut source)


    _set_attr(tp, "__bind__", bound)  #64 (line in Coconut source)
    _set_attr(tp, "__pure__", staticmethod(lambda x: variable_and_shapes()[0](x)))  #65 (line in Coconut source)
    missing = [  #66 (line in Coconut source)
        cls for cls,  #67 (line in Coconut source)
        name in (  #68 (line in Coconut source)
            (Functor, "__fmap__"),  #69 (line in Coconut source)
            (Foldable, "__toList__"),  #70 (line in Coconut source)
            (Traversable, "__traverse__")) if  #71 (line in Coconut source)
        not (defines)(tp, name)]  #73 (line in Coconut source)
    if constructors_of(tp):  #75 (line in Coconut source)
        variable_and_shapes()  # (a type that's already there can be checked right away)  #76 (line in Coconut source)
    return _coconut_tail_call_of(deriving(*missing))(tp)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeBound)  #31 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _bind_in(shape: Shape, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #80 (line in Coconut source)
        """Substitutes in each of the terms and scopes in a value."""  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(shape, _coconut.unhandled_data_type(Constant, 0)[0] or Constant) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Element, 0)[0] or Element) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Inside, 1)[0] or Inside) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Parts, 1)[0] or Parts) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Perhaps, 1)[0] or Perhaps) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(shape)  #80 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Constant, 'Constant', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Parts, 'Parts', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Constant, _coconut.typing.cast(Constant, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.is_instance(shape, _coconut_case_instance_0):  #83 (line in Coconut source)
            return x  #83 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(shape, _coconut_case_instance_1):  #84 (line in Coconut source)
            raise TypeError("makeBound: a variable has to be in a constructor of its own")  #85 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.isinstance(shape, Inside) and _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Inside)(shape))[0]  #86 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_2)  #86 (line in Coconut source)
            _coconut_case_x_0 = x  #86 (line in Coconut source)
            if (defines)(_coconut_case_x_0, "__boundBind__"):  #86 (line in Coconut source)
                return boundBind(_coconut_case_x_0, func)  #86 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.isinstance(shape, Inside) and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Inside)(shape))[0]  #87 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_3)  #87 (line in Coconut source)
            return (bind)(_coconut_case_x_1, func)  #87 (line in Coconut source)
        if _coconut.isinstance(shape, Inside):  #88 (line in Coconut source)
            _coconut_case_shape_0 = _coconut_case_xs_0 = _coconut_sentinel  #88 (line in Coconut source)
            return fmap(_coconut_partial(_bind_in, _coconut_case_shape_0, func), _coconut_case_xs_0)  #88 (line in Coconut source)
        if _coconut.isinstance(shape, Parts):  #90 (line in Coconut source)
            shapes = _coconut_case_xs_1 = _coconut_sentinel  #89 (line in Coconut source)
            return tuple(  #89 (line in Coconut source)
                _coconut.map(lambda shape, x: _bind_in(shape, func, x), shapes, _coconut_case_xs_1))  #90 (line in Coconut source)
        _coconut_case_item_2 = x  #92 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps) and _coconut.bool():  #92 (line in Coconut source)
            assert _coconut_case_item_2 is None  #92 (line in Coconut source)
            return None  #92 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps):  #93 (line in Coconut source)
            _coconut_case_shape_1 = _coconut_case_x_2 = _coconut_sentinel  #93 (line in Coconut source)
            return _bind_in(_coconut_case_shape_1, func, _coconut_case_x_2)  #93 (line in Coconut source)
        if _coconut.isinstance(shape, Result):  #94 (line in Coconut source)
            f = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_case_shape_2 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[1]  #94 (line in Coconut source)
            return _coconut_base_compose(f, (_coconut_partial(_bind_in, _coconut_case_shape_2, func), 0, False))  #94 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('1 shape, func, x', {"shape": 'Shape', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #80 (line in Coconut source)
    def _bind_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """Substitutes in each of the terms and scopes in a value."""  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_sentinel  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Constant if TYPE_CHECKING or _coconut_type(Constant) is _coconut_type else _coconut_checkable(Constant)):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Constant, 'Constant', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #83 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Constant, 'Constant', 0, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return x  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3:  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element)):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Element, 'Element', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Element, 'Element', 0, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                raise TypeError("makeBound: a variable has to be in a constructor of its own")  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if not TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Inside if TYPE_CHECKING or _coconut_type(Inside) is _coconut_type else _coconut_checkable(Inside))) if 1 <= _coconut_match_args_len <= 3 else False  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #86 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Inside if TYPE_CHECKING or _coconut_type(Inside) is _coconut_type else _coconut_checkable(Inside))):  #86 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_8, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #86 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_0[0]  #86 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_11, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element)):  #86 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_11, Element, 'Element', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                                if _coconut_match_temp_1 is not None:  #86 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #86 (line in Coconut source)
                                    _coconut_match_check_0 = None  #86 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_11, Element, 'Element', 0, ())  #86 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #86 (line in Coconut source)
                            _coconut_match_check_0 = None  #86 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Inside, 'Inside', 1, ())  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    func = _coconut_match_set_name_func  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)
                    if (defines)(x, "__boundBind__"):  #86 (line in Coconut source)

                        return _coconut_tail_call_of(boundBind)(x, func)  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        _coconut_match_check_0 = False  #86 (line in Coconut source)
                        if not TYPE_CHECKING:  #86 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Inside if TYPE_CHECKING or _coconut_type(Inside) is _coconut_type else _coconut_checkable(Inside))) if 1 <= _coconut_match_args_len <= 3 else False  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Inside if TYPE_CHECKING or _coconut_type(Inside) is _coconut_type else _coconut_checkable(Inside))):  #87 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, Inside, 'Inside', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #87 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_13  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #87 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #87 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #87 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_16 or _coconut.isinstance(_coconut_match_temp_16, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element))):  #87 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Element, 'Element', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #87 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #87 (line in Coconut source)
                                    _coconut_match_check_0 = None  #87 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_16, Element, 'Element', 0, ())  #87 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #87 (line in Coconut source)
                            _coconut_match_check_0 = None  #87 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Inside, 'Inside', 1, ())  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    func = _coconut_match_set_name_func  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(x, func)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #88 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Inside if TYPE_CHECKING or _coconut_type(Inside) is _coconut_type else _coconut_checkable(Inside))):  #88 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, Inside, 'Inside', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_19  #88 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_20  #88 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_shape = _coconut_match_temp_21[0]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #88 (line in Coconut source)
                            _coconut_match_check_0 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Inside, 'Inside', 1, ())  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    shape = _coconut_match_set_name_shape  #88 (line in Coconut source)
                    func = _coconut_match_set_name_func  #88 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #88 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(_bind_in, shape, func), xs)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Parts if TYPE_CHECKING or _coconut_type(Parts) is _coconut_type else _coconut_checkable(Parts)):  #89 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, Parts, 'Parts', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_23  #89 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_24  #89 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_shapes = _coconut_match_temp_25[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #89 (line in Coconut source)
                        _coconut_match_check_0 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Parts, 'Parts', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #89 (line in Coconut source)

                return tuple(  #89 (line in Coconut source)
                    _coconut.map(lambda shape, x: _bind_in(shape, func, x), shapes, xs))  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 3:  #92 (line in Coconut source)
                if _coconut_match_args[2] is None:  #92 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Perhaps if TYPE_CHECKING or _coconut_type(Perhaps) is _coconut_type else _coconut_checkable(Perhaps)):  #92 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_26, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #92 (line in Coconut source)
                            _coconut_match_check_0 = None  #92 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, Perhaps, 'Perhaps', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return None  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #93 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_2 is _coconut_match_temp_27 or _coconut.isinstance(_coconut_match_temp_27, Perhaps if TYPE_CHECKING or _coconut_type(Perhaps) is _coconut_type else _coconut_checkable(Perhaps))):  #93 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, Perhaps, 'Perhaps', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_28  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #93 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_30[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #93 (line in Coconut source)
                        _coconut_match_check_0 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Perhaps, 'Perhaps', 1, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return _coconut_tail_call_of(_bind_in)(shape, func, x)  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #94 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result)):  #94 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_31, Result, 'Result', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_32  #94 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_33  #94 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_34[1]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #94 (line in Coconut source)
                        _coconut_match_check_0 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, Result, 'Result', 2, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #94 (line in Coconut source)
                func = _coconut_match_set_name_func  #94 (line in Coconut source)
                f = _coconut_match_set_name_f  #94 (line in Coconut source)

                return _coconut_base_compose(f, (_coconut_partial(_bind_in, shape, func), 0, False))  #94 (line in Coconut source)



        if not _coconut_match_check_0:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bind_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #80 (line in Coconut source)




__all__ = [  #97 (line in Coconut source)
    "makeBound",]  #98 (line in Coconut source)
