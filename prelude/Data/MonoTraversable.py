#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x834eec17

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/MonoTraversable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MonoTraversable: folding, mapping, and traversing containers that can only
hold one type of element, such as strs and bytes, along with all of the others
(the mono-traversable package). Every function has an o in front of its name.

    omap(x => x ^ 32, b"abc") == b"ABC"
    oall(isDigit, "2027")
    otraverse(c => Just(c) if c.isalpha() else Nothing(), "abc") == Just("abc")

The elements of a mapping are its values. The functions here whose names end in
Ex raise an error for an empty container, and those in May give a Maybe; or see
Data.NonNull, for containers that aren't empty.

Where Haskell knows what type to make (opoint), it's the first argument.
Element and the other type families aren't here, and neither is GrowingAppend,
a class without any methods.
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



from itertools import islice as _islice  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import mappend  #22 (line in Coconut source)
from prelude.base.classes import mconcat  #22 (line in Coconut source)
from prelude.base.classes import mempty  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import rebuild  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.foldable import foldMap  #25 (line in Coconut source)
from prelude.base.foldable import foldlM  #25 (line in Coconut source)
from prelude.base.foldable import foldr  #25 (line in Coconut source)
from prelude.base.foldable import foldr1  #25 (line in Coconut source)
from prelude.base.foldable import toList  #25 (line in Coconut source)
from prelude.base.foldable import toList_  #25 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.base.instances import defines  #34 (line in Coconut source)
from prelude.base.instances import method  #34 (line in Coconut source)
from prelude.base.types import compare  #35 (line in Coconut source)
from prelude.base.types import GT  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Ordering  #35 (line in Coconut source)
from prelude.base.types import error  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
import prelude.Control.Comonad as _Comonad  #38 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #39 (line in Coconut source)
from prelude.typevars import TypeForm  #40 (line in Coconut source)
from prelude.util import curried  #41 (line in Coconut source)
from prelude.util import type_parts  #41 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def _like(example: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #44 (line in Coconut source)
        """A container of the same type as another one, or a list for those that can't be made."""  #44 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(NonEmpty, _coconut.typing.cast(NonEmpty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #47 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #47 (line in Coconut source)
            _coconut_case_example_0 = example  #47 (line in Coconut source)
            _coconut_where_found_0 = [*xs,]  #50 (line in Coconut source)
            return (NonEmpty(_coconut_where_found_0[0],  #47 (line in Coconut source)
                _coconut_where_found_0[1:]) if _coconut_where_found_0 else [])  #48 (line in Coconut source)

        _coconut_case_example_1 = example  #51 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__fromElements__"):  #51 (line in Coconut source)
            return (method(_coconut_case_example_1, "__fromElements__")(xs))  #52 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #54 (line in Coconut source)
        return rebuild(_coconut_case_example_2, xs)  #54 (line in Coconut source)


else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 example, xs', {"example": 'T.Any', "xs": '_coconut.typing.Iterable[T.Any]', "return": 'T.Any'})  #44 (line in Coconut source)
    def _like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """A container of the same type as another one, or a list for those that can't be made."""  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, NonEmpty):  #47 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_0  #47 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                example = _coconut_match_set_name_example  #47 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #47 (line in Coconut source)

                _coconut_where_found_0 = [*xs,]  #50 (line in Coconut source)
                if _coconut_where_found_0:  #47 (line in Coconut source)
                    return _coconut_tail_call_of(NonEmpty)(_coconut_where_found_0[0], _coconut_where_found_0[1:])  #47 (line in Coconut source)
                return []  #47 (line in Coconut source)


        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #51 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #51 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                example = _coconut_match_set_name_example  #51 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #51 (line in Coconut source)
                if (defines)(example, "__fromElements__"):  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fromElements__"))(xs)  #52 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #54 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #54 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #54 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                example = _coconut_match_set_name_example  #54 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #54 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, xs)  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _like', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _append(xs: T.Any, ys: T.Any) -> T.Any:  #57 (line in Coconut source)
        """Two sequences in one. (<> on tuples joins each of their elements instead.)"""  #57 (line in Coconut source)

        _coconut_case_item_0 = xs  #60 (line in Coconut source)
        if _coconut.bool():  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, tuple)  #60 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_0  #60 (line in Coconut source)
            _coconut_case_ys_0 = ys  #60 (line in Coconut source)
            if type(_coconut_case_xs_0) is tuple:  #60 (line in Coconut source)
                return (*_coconut_case_xs_0, *_coconut_case_ys_0)  #60 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #61 (line in Coconut source)
        return (mappend)(_coconut_case_xs_1, ys)  #61 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #57 (line in Coconut source)
    def _append(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """Two sequences in one. (<> on tuples joins each of their elements instead.)"""  #57 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #60 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #60 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, tuple):  #60 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #60 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_7  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #60 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #60 (line in Coconut source)
                if type(xs) is tuple:  #60 (line in Coconut source)

                    return (*xs, *ys)  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #61 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #61 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #61 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_9  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #61 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #61 (line in Coconut source)

                return _coconut_tail_call_of((mappend))(xs, ys)  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _append', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def omap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #64 (line in Coconut source)
    """
    omap :: MonoFunctor mono => (Element mono -> Element mono) -> mono -> mono
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omap)  #64 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def replaceElem(old: T.Any, new: T.Any, xs: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #71 (line in Coconut source)
    """
    replaceElem :: (MonoFunctor mono, Eq (Element mono)) => Element mono -> Element mono -> mono -> mono
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(omap)(lambda x: new if x == old else x, xs)  #75 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceElem)  #71 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def ofoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    ofoldMap :: (MonoFoldable mono, Monoid m) => (Element mono -> m) -> mono -> m
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, toList(xs))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldMap)  #81 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def ofoldr(func: _coconut.typing.Callable[[T.Any, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: T.Any) -> _coconut_typevar_B_0:  #88 (line in Coconut source)
    """
    ofoldr :: MonoFoldable mono => (Element mono -> b -> b) -> b -> mono -> b
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(func, init, xs)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldr)  #88 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #95 (line in Coconut source)

def ofoldl_(func: _coconut.typing.Callable[[_coconut_typevar_B_1, T.Any], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: T.Any) -> _coconut_typevar_B_1:  #95 (line in Coconut source)
    """
    ofoldl' :: MonoFoldable mono => (a -> Element mono -> a) -> a -> mono -> a
    """  #98 (line in Coconut source)
    return reduce(func, toList(xs), init)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldl_)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def otoList(xs: T.Any) -> T.List[T.Any]:  #102 (line in Coconut source)
    """
    otoList :: MonoFoldable mono => mono -> [Element mono]
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(toList_)(xs)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(otoList)  #102 (line in Coconut source)


def oall(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> bool:  #109 (line in Coconut source)
    """
    oall :: MonoFoldable mono => (Element mono -> Bool) -> mono -> Bool
    """  #112 (line in Coconut source)
    return (  #113 (line in Coconut source)
        (all)(  #117 (line in Coconut source)
        (map)(pred,  #116 (line in Coconut source)
        (toList)(xs))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oall)  #109 (line in Coconut source)


def oany(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> bool:  #121 (line in Coconut source)
    """
    oany :: MonoFoldable mono => (Element mono -> Bool) -> mono -> Bool
    """  #124 (line in Coconut source)
    return (  #125 (line in Coconut source)
        (any)(  #129 (line in Coconut source)
        (map)(pred,  #128 (line in Coconut source)
        (toList)(xs))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oany)  #121 (line in Coconut source)


def onull(xs: T.Any) -> bool:  #133 (line in Coconut source)
    """
    onull :: MonoFoldable mono => mono -> Bool
    """  #136 (line in Coconut source)
    return not [*_islice(toList(xs), 1),]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onull)  #133 (line in Coconut source)


def olength(xs: T.Any) -> int:  #140 (line in Coconut source)
    """
    olength :: MonoFoldable mono => mono -> Int
    """  #143 (line in Coconut source)
    return len(toList_(xs))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(olength)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def olength64(xs: T.Any) -> int:  #147 (line in Coconut source)
    """
    olength64 :: MonoFoldable mono => mono -> Int64
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(olength)(xs)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(olength64)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def ocompareLength(xs: T.Any, n: int) -> Ordering:  #154 (line in Coconut source)
    """
    ocompareLength :: (MonoFoldable mono, Integral i) => mono -> i -> Ordering
    -- without looking any further than it has to
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(compare)(len([*_islice(toList(xs), max(n, 0) + 1),]), n)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ocompareLength)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def otraverse_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #162 (line in Coconut source)
    """
    otraverse_ :: (MonoFoldable mono, Applicative f) => (Element mono -> f b) -> mono -> f ()
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, rest: (seqM)(func(x), rest), pure(()), xs)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(otraverse_)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def ofor_(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #169 (line in Coconut source)
    """
    ofor_ :: (MonoFoldable mono, Applicative f) => mono -> (Element mono -> f b) -> f ()
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(otraverse_)(func, xs)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofor_)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def omapM_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    omapM_ :: (MonoFoldable mono, Applicative m) => (Element mono -> m ()) -> mono -> m ()
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(otraverse_)(func, xs)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omapM_)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def oforM_(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #183 (line in Coconut source)
    """
    oforM_ :: (MonoFoldable mono, Applicative m) => mono -> (Element mono -> m ()) -> m ()
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(otraverse_)(func, xs)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oforM_)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def ofoldlM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, xs: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    ofoldlM :: (MonoFoldable mono, Monad m) => (a -> Element mono -> m a) -> a -> mono -> m a
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(func, init, toList(xs))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldlM)  #190 (line in Coconut source)


ofoldM = ofoldlM  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def oelem(x: T.Any, xs: T.Any) -> bool:  #200 (line in Coconut source)
    """
    oelem :: (MonoFoldable mono, Eq (Element mono)) => Element mono -> mono -> Bool
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(oany)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), xs)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oelem)  #200 (line in Coconut source)


def onotElem(x: T.Any, xs: T.Any) -> bool:  #207 (line in Coconut source)
    """
    onotElem :: (MonoFoldable mono, Eq (Element mono)) => Element mono -> mono -> Bool
    """  #210 (line in Coconut source)
    return not oelem(x, xs)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onotElem)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def osum(xs: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    osum :: (MonoFoldable mono, Num (Element mono)) => mono -> Element mono
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(ofoldl_)((_coconut.operator.add), 0, xs)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(osum)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def oproduct(xs: T.Any) -> T.Any:  #221 (line in Coconut source)
    """
    oproduct :: (MonoFoldable mono, Num (Element mono)) => mono -> Element mono
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(ofoldl_)((_coconut.operator.mul), 1, xs)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oproduct)  #221 (line in Coconut source)


def oand(xs: T.Any) -> bool:  #228 (line in Coconut source)
    """
    oand :: (Element mono ~ Bool, MonoFoldable mono) => mono -> Bool
    """  #231 (line in Coconut source)
    return all(toList(xs))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oand)  #228 (line in Coconut source)


def oor(xs: T.Any) -> bool:  #235 (line in Coconut source)
    """
    oor :: (Element mono ~ Bool, MonoFoldable mono) => mono -> Bool
    """  #238 (line in Coconut source)
    return any(toList(xs))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oor)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def oconcatMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    oconcatMap :: (MonoFoldable mono, Monoid m) => (Element mono -> m) -> mono -> m
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(ofoldMap)(func, xs)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oconcatMap)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def ofold(xs: T.Any) -> T.Any:  #249 (line in Coconut source)
    """
    ofold :: (MonoFoldable mono, Monoid (Element mono)) => mono -> Element mono
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)(toList_(xs))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofold)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def oconcat(xs: T.Any) -> T.Any:  #256 (line in Coconut source)
    """
    oconcat :: (MonoFoldable mono, Monoid (Element mono)) => mono -> Element mono
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(ofold)(xs)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oconcat)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def osequence_(xs: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    osequence_ :: (Applicative m, MonoFoldable mono, Element mono ~ (m ())) => mono -> m ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(otraverse_)(lambda x: x, xs)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(osequence_)  #263 (line in Coconut source)


@curried  #270 (line in Coconut source)
@_coconut_tco  #271 (line in Coconut source)
@_coconut_lazy_annotated  #271 (line in Coconut source)
def ofoldlUnwrap(  #271 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #272 (line in Coconut source)
    begin: T.Any,  #273 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #274 (line in Coconut source)
    xs: T.Any  #275 (line in Coconut source)
    ) -> T.Any:  #276 (line in Coconut source)
    """
    ofoldlUnwrap :: MonoFoldable mono => (x -> Element mono -> x) -> x -> (x -> b) -> mono -> b
    -- for Control.Foldl's purely: purely(ofoldlUnwrap, fold)(xs)
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(done)(ofoldl_(step, begin, xs))  #281 (line in Coconut source)



@curried  #284 (line in Coconut source)
@_coconut_tco  #285 (line in Coconut source)
@_coconut_lazy_annotated  #285 (line in Coconut source)
def ofoldMUnwrap(  #285 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #286 (line in Coconut source)
    begin: T.Any,  #287 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #288 (line in Coconut source)
    xs: T.Any  #289 (line in Coconut source)
    ) -> T.Any:  #290 (line in Coconut source)
    """
    ofoldMUnwrap :: (Monad m, MonoFoldable mono) => (x -> Element mono -> m x) -> m x -> (x -> m b) -> mono -> m b
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(begin, (lambda x: ofoldlM(step, x, xs))), done)  #294 (line in Coconut source)



if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def ointercalate(sep: T.Any, xs: T.Any) -> T.Any:  #297 (line in Coconut source)
        """
    ointercalate :: (MonoFoldable mono, Monoid (Element mono)) => Element mono -> mono -> Element mono
    -- tuples are sequences here too, so they're put after one another
    """  #297 (line in Coconut source)

        _coconut_case_item_1 = sep  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_sep_0 = _coconut_sentinel  #303 (line in Coconut source)
            return _coconut_case_sep_0.join(toList(xs))  #303 (line in Coconut source)
        _coconut_case_sep_1 = _coconut_sentinel  #304 (line in Coconut source)
        _coconut_where_parts_0 = toList_(xs)  #308 (line in Coconut source)


        # What fails for an empty container:


        return (  #304 (line in Coconut source)
            reduce(lambda acc, x: (_append)((_append)(acc, _coconut_case_sep_1), x), _coconut_where_parts_0) if _coconut_where_parts_0 else  #305 (line in Coconut source)
            (asTypeOf)(mempty, _coconut_case_sep_1))  #306 (line in Coconut source)

else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('0 sep, xs', {"sep": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #297 (line in Coconut source)
    def ointercalate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """
    ointercalate :: (MonoFoldable mono, Monoid (Element mono)) => Element mono -> mono -> Element mono
    -- tuples are sequences here too, so they're put after one another
    """  #297 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
        if not _coconut_match_check_2:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("sep" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sep")  #303 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #303 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, (str, bytes)):  #303 (line in Coconut source)
                    _coconut_match_set_name_sep = _coconut_match_temp_10  #303 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_11  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_match_check_2:  #303 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #303 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #303 (line in Coconut source)

                return _coconut_tail_call_of(sep.join)(toList(xs))  #303 (line in Coconut source)

        if not _coconut_match_check_2:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("sep" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sep")  #304 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #304 (line in Coconut source)
                _coconut_match_set_name_sep = _coconut_match_temp_12  #304 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_2 = True  #304 (line in Coconut source)
            if _coconut_match_check_2:  #304 (line in Coconut source)
                sep = _coconut_match_set_name_sep  #304 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #304 (line in Coconut source)

                _coconut_where_parts_0 = toList_(xs)  #308 (line in Coconut source)





                if _coconut_where_parts_0:  #305 (line in Coconut source)
                    return reduce(lambda acc, x: (_append)((_append)(acc, sep), x), _coconut_where_parts_0)  #305 (line in Coconut source)
                return _coconut_tail_call_of((asTypeOf))(mempty, sep)  #306 (line in Coconut source)


        if _coconut_match_check_2 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ointercalate', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)




@_coconut_tco  #314 (line in Coconut source)
def _some(name: str, xs: T.Any) -> T.List[T.Any]:  #314 (line in Coconut source)
    """All of a container's elements, of which there has to be one."""  #315 (line in Coconut source)
    _coconut_where_found_1 = toList_(xs)  #317 (line in Coconut source)


    if _coconut_where_found_1:  #316 (line in Coconut source)
        return _coconut_where_found_1  #316 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.MonoTraversable.{name}: empty container")  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #314 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _may(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #320 (line in Coconut source)
    if onull(xs):  #321 (line in Coconut source)
        return nothing  #321 (line in Coconut source)
    return _coconut_tail_call_of(Just)(func(xs))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_may)  #320 (line in Coconut source)


def ofoldMap1Ex(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #324 (line in Coconut source)
    """
    ofoldMap1Ex :: (MonoFoldable mono, Semigroup m) => (Element mono -> m) -> mono -> m
    """  #327 (line in Coconut source)
    return reduce(mappend, map(func, _some("ofoldMap1Ex", xs)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldMap1Ex)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def ofoldr1Ex(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #331 (line in Coconut source)
    """
    ofoldr1Ex :: MonoFoldable mono => (Element mono -> Element mono -> Element mono) -> mono -> Element mono
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(foldr1)(func, _some("ofoldr1Ex", xs))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldr1Ex)  #331 (line in Coconut source)


def ofoldl1Ex_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #338 (line in Coconut source)
    """
    ofoldl1Ex' :: MonoFoldable mono => (Element mono -> Element mono -> Element mono) -> mono -> Element mono
    """  #341 (line in Coconut source)
    return reduce(func, _some("ofoldl1Ex'", xs))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldl1Ex_)  #338 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    def headEx(xs: T.Any) -> T.Any:  #345 (line in Coconut source)
        """
    headEx :: MonoFoldable mono => mono -> Element mono
    """  #345 (line in Coconut source)

        _coconut_where_first_0 = [*_islice(toList(xs), 1),]  #353 (line in Coconut source)


        return (  #350 (line in Coconut source)
            _coconut_where_first_0[0] if _coconut_where_first_0 else error("Data.MonoTraversable.headEx: empty container"))  #351 (line in Coconut source)

else:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'T.Any'})  #345 (line in Coconut source)
    def headEx(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)
        """
    headEx :: MonoFoldable mono => mono -> Element mono
    """  #345 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #350 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #350 (line in Coconut source)

                _coconut_where_first_0 = [*_islice(toList(xs), 1),]  #353 (line in Coconut source)


                if _coconut_where_first_0:  #351 (line in Coconut source)
                    return _coconut_where_first_0[0]  #351 (line in Coconut source)
                return _coconut_tail_call_of(error)("Data.MonoTraversable.headEx: empty container")  #351 (line in Coconut source)


        if _coconut_match_check_3 is False:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headEx', _coconut_match_args, _coconut_match_kwargs)  #345 (line in Coconut source)




def lastEx(xs: T.Any) -> T.Any:  #356 (line in Coconut source)
    """
    lastEx :: MonoFoldable mono => mono -> Element mono
    """  #359 (line in Coconut source)
    return _some("lastEx", xs)[-1]  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastEx)  #356 (line in Coconut source)


unsafeHead = headEx  #363 (line in Coconut source)
unsafeLast = lastEx  #364 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def headMay(xs: T.Any) -> Maybe[T.Any]:  #367 (line in Coconut source)
    """
    headMay :: MonoFoldable mono => mono -> Maybe (Element mono)
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_may)(headEx, xs)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headMay)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def lastMay(xs: T.Any) -> Maybe[T.Any]:  #374 (line in Coconut source)
    """
    lastMay :: MonoFoldable mono => mono -> Maybe (Element mono)
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_may)(lastEx, xs)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastMay)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def maximumByEx(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any) -> T.Any:  #381 (line in Coconut source)
    """
    maximumByEx :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> mono -> Element mono
    -- the last of several that are equal
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(ofoldl1Ex_)(lambda x, y: x if comp(x, y) == GT() else y, xs)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByEx)  #381 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def minimumByEx(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any) -> T.Any:  #389 (line in Coconut source)
    """
    minimumByEx :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> mono -> Element mono
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(ofoldl1Ex_)(lambda x, y: y if comp(x, y) == GT() else x, xs)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByEx)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def maximumEx(xs: T.Any) -> T.Any:  #396 (line in Coconut source)
    """
    maximumEx :: (MonoFoldable mono, Ord (Element mono)) => mono -> Element mono
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(maximumByEx)(compare, xs)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumEx)  #396 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def minimumEx(xs: T.Any) -> T.Any:  #403 (line in Coconut source)
    """
    minimumEx :: (MonoFoldable mono, Ord (Element mono)) => mono -> Element mono
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(minimumByEx)(compare, xs)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumEx)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def maximumMay(xs: T.Any) -> Maybe[T.Any]:  #410 (line in Coconut source)
    """
    maximumMay :: (MonoFoldable mono, Ord (Element mono)) => mono -> Maybe (Element mono)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_may)(maximumEx, xs)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumMay)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def minimumMay(xs: T.Any) -> Maybe[T.Any]:  #417 (line in Coconut source)
    """
    minimumMay :: (MonoFoldable mono, Ord (Element mono)) => mono -> Maybe (Element mono)
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(_may)(minimumEx, xs)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumMay)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def maximumByMay(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any) -> Maybe[T.Any]:  #424 (line in Coconut source)
    """
    maximumByMay :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> mono -> Maybe (Element mono)
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_may)(_coconut_partial(maximumByEx, comp), xs)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByMay)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def minimumByMay(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: T.Any) -> Maybe[T.Any]:  #431 (line in Coconut source)
    """
    minimumByMay :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> mono -> Maybe (Element mono)
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(_may)(_coconut_partial(minimumByEx, comp), xs)  #435 (line in Coconut source)


# Traversals, and the rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByMay)  #431 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def otraverse(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #441 (line in Coconut source)
    """
    otraverse :: (MonoTraversable mono, Applicative f) => (Element mono -> f (Element mono)) -> mono -> f mono
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(otraverse)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def omapM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #448 (line in Coconut source)
    """
    omapM :: (MonoTraversable mono, Applicative m) => (Element mono -> m (Element mono)) -> mono -> m mono
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omapM)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def ofor(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #455 (line in Coconut source)
    """
    ofor :: (MonoTraversable mono, Applicative f) => mono -> (Element mono -> f (Element mono)) -> f mono
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofor)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def oforM(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #462 (line in Coconut source)
    """
    oforM :: (MonoTraversable mono, Applicative f) => mono -> (Element mono -> f (Element mono)) -> f mono
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oforM)  #462 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #469 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def opoint(tp: TypeForm[_coconut_typevar_M_2], x: T.Any) -> _coconut_typevar_M_2:  #469 (line in Coconut source)
    """
    opoint :: MonoPointed mono => Element mono -> mono
    -- a container of the type tp with just x in it
    """  #473 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #475 (line in Coconut source)


    return _coconut_tail_call_of(_pointed)(_coconut_where_origin_0, _coconut_where_args_0, x)  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(opoint)  #469 (line in Coconut source)


if TYPE_CHECKING:  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def _pointed(tp: T.Any, args: _coconut.typing.Sequence[T.Any], x: T.Any) -> T.Any:  #478 (line in Coconut source)

        _coconut_case_tp_0 = tp  #480 (line in Coconut source)
        _coconut_case_x_0 = x  #480 (line in Coconut source)
        if (defines)(_coconut_case_tp_0, "__opoint__"):  #480 (line in Coconut source)
            return method(_coconut_case_tp_0, "__opoint__")(args, _coconut_case_x_0)  #480 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #481 (line in Coconut source)
        _coconut_case_x_1 = x  #481 (line in Coconut source)
        if (defines)(_coconut_case_tp_1, "__pure__"):  #481 (line in Coconut source)
            return method(_coconut_case_tp_1, "__pure__")(_coconut_case_x_1)  #481 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #482 (line in Coconut source)
        return _like(_coconut_case_tp_2, [x,])  #482 (line in Coconut source)


else:  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    @_coconut_match_params('0 tp, args, x', {"tp": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "x": 'T.Any', "return": 'T.Any'})  #478 (line in Coconut source)
    def _pointed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #478 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #478 (line in Coconut source)
        if not _coconut_match_check_4:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #480 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #480 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #480 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_15  #480 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #480 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #480 (line in Coconut source)
                if not _coconut_match_kwargs:  #480 (line in Coconut source)
                    _coconut_match_check_4 = True  #480 (line in Coconut source)
            if _coconut_match_check_4:  #480 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #480 (line in Coconut source)
                args = _coconut_match_set_name_args  #480 (line in Coconut source)
                x = _coconut_match_set_name_x  #480 (line in Coconut source)
                if (defines)(tp, "__opoint__"):  #480 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__opoint__"))(args, x)  #480 (line in Coconut source)
                else:  #480 (line in Coconut source)
                    _coconut_match_check_4 = False  #480 (line in Coconut source)

        if not _coconut_match_check_4:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #481 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #481 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18  #481 (line in Coconut source)
                if not _coconut_match_kwargs:  #481 (line in Coconut source)
                    _coconut_match_check_4 = True  #481 (line in Coconut source)
            if _coconut_match_check_4:  #481 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #481 (line in Coconut source)
                x = _coconut_match_set_name_x  #481 (line in Coconut source)
                if (defines)(tp, "__pure__"):  #481 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__pure__"))(x)  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_4 = False  #481 (line in Coconut source)

        if not _coconut_match_check_4:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #482 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #482 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_4 = True  #482 (line in Coconut source)
            if _coconut_match_check_4:  #482 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)

                return _coconut_tail_call_of(_like)(tp, [x,])  #482 (line in Coconut source)



        if _coconut_match_check_4 is False:  #478 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pointed', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)




if TYPE_CHECKING:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def oextract(xs: T.Any) -> T.Any:  #485 (line in Coconut source)
        """
    oextract :: MonoComonad mono => mono -> Element mono
    """  #485 (line in Coconut source)

        _coconut_case_xs_2 = xs  #490 (line in Coconut source)
        if (defines)(_coconut_case_xs_2, "__extract__"):  #490 (line in Coconut source)
            return _Comonad.extract(_coconut_case_xs_2)  #490 (line in Coconut source)
        _coconut_case_xs_3 = _coconut_sentinel  #491 (line in Coconut source)
        return headEx(_coconut_case_xs_3)  #491 (line in Coconut source)


else:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'T.Any'})  #485 (line in Coconut source)
    def oextract(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
        """
    oextract :: MonoComonad mono => mono -> Element mono
    """  #485 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #485 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #485 (line in Coconut source)
        if not _coconut_match_check_5:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #490 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_20  #490 (line in Coconut source)
                if not _coconut_match_kwargs:  #490 (line in Coconut source)
                    _coconut_match_check_5 = True  #490 (line in Coconut source)
            if _coconut_match_check_5:  #490 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #490 (line in Coconut source)
                if (defines)(xs, "__extract__"):  #490 (line in Coconut source)

                    return _coconut_tail_call_of(_Comonad.extract)(xs)  #490 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    _coconut_match_check_5 = False  #490 (line in Coconut source)

        if not _coconut_match_check_5:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #491 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #491 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_21  #491 (line in Coconut source)
                if not _coconut_match_kwargs:  #491 (line in Coconut source)
                    _coconut_match_check_5 = True  #491 (line in Coconut source)
            if _coconut_match_check_5:  #491 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #491 (line in Coconut source)

                return _coconut_tail_call_of(headEx)(xs)  #491 (line in Coconut source)



        if _coconut_match_check_5 is False:  #485 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def oextract', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)




if TYPE_CHECKING:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def oextend(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #494 (line in Coconut source)
        """
    oextend :: MonoComonad mono => (mono -> Element mono) -> mono -> mono
    """  #494 (line in Coconut source)

        _coconut_case_xs_4 = xs  #499 (line in Coconut source)
        if (defines)(_coconut_case_xs_4, "__extend__"):  #499 (line in Coconut source)
            return _Comonad.extend(func, _coconut_case_xs_4)  #499 (line in Coconut source)
        _coconut_case_xs_5 = _coconut_sentinel  #500 (line in Coconut source)
        _coconut_where_items_0 = toList_(_coconut_case_xs_5)  #503 (line in Coconut source)


        return _like(  #500 (line in Coconut source)
            _coconut_case_xs_5, [func(_like(_coconut_case_xs_5, _coconut_where_items_0[i:])) for i in range(len(_coconut_where_items_0))])  #501 (line in Coconut source)

else:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #494 (line in Coconut source)
    def oextend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)
        """
    oextend :: MonoComonad mono => (mono -> Element mono) -> mono -> mono
    """  #494 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #494 (line in Coconut source)
        if not _coconut_match_check_6:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #499 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #499 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_22  #499 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_23  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_6 = True  #499 (line in Coconut source)
            if _coconut_match_check_6:  #499 (line in Coconut source)
                func = _coconut_match_set_name_func  #499 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #499 (line in Coconut source)
                if (defines)(xs, "__extend__"):  #499 (line in Coconut source)

                    return _coconut_tail_call_of(_Comonad.extend)(func, xs)  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_match_check_6 = False  #499 (line in Coconut source)

        if not _coconut_match_check_6:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #500 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #500 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #500 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_24  #500 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_25  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_6 = True  #500 (line in Coconut source)
            if _coconut_match_check_6:  #500 (line in Coconut source)
                func = _coconut_match_set_name_func  #500 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #500 (line in Coconut source)

                _coconut_where_items_0 = toList_(xs)  #503 (line in Coconut source)


                return _coconut_tail_call_of(_like)(  #500 (line in Coconut source)
                    xs, [func(_like(xs, _coconut_where_items_0[i:])) for i in range(len(_coconut_where_items_0))])  #501 (line in Coconut source)


        if _coconut_match_check_6 is False:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def oextend', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)




__all__ = [  #506 (line in Coconut source)
    "headEx",  #507 (line in Coconut source)
    "headMay",  #508 (line in Coconut source)
    "lastEx",  #509 (line in Coconut source)
    "lastMay",  #510 (line in Coconut source)
    "maximumByEx",  #511 (line in Coconut source)
    "maximumByMay",  #512 (line in Coconut source)
    "maximumEx",  #513 (line in Coconut source)
    "maximumMay",  #514 (line in Coconut source)
    "minimumByEx",  #515 (line in Coconut source)
    "minimumByMay",  #516 (line in Coconut source)
    "minimumEx",  #517 (line in Coconut source)
    "minimumMay",  #518 (line in Coconut source)
    "oall",  #519 (line in Coconut source)
    "oand",  #520 (line in Coconut source)
    "oany",  #521 (line in Coconut source)
    "ocompareLength",  #522 (line in Coconut source)
    "oconcat",  #523 (line in Coconut source)
    "oconcatMap",  #524 (line in Coconut source)
    "oelem",  #525 (line in Coconut source)
    "oextend",  #526 (line in Coconut source)
    "oextract",  #527 (line in Coconut source)
    "ofold",  #528 (line in Coconut source)
    "ofoldl1Ex_",  #529 (line in Coconut source)
    "ofoldl_",  #530 (line in Coconut source)
    "ofoldlM",  #531 (line in Coconut source)
    "ofoldlUnwrap",  #532 (line in Coconut source)
    "ofoldM",  #533 (line in Coconut source)
    "ofoldMap",  #534 (line in Coconut source)
    "ofoldMap1Ex",  #535 (line in Coconut source)
    "ofoldMUnwrap",  #536 (line in Coconut source)
    "ofoldr",  #537 (line in Coconut source)
    "ofoldr1Ex",  #538 (line in Coconut source)
    "ofor",  #539 (line in Coconut source)
    "ofor_",  #540 (line in Coconut source)
    "oforM",  #541 (line in Coconut source)
    "oforM_",  #542 (line in Coconut source)
    "ointercalate",  #543 (line in Coconut source)
    "olength",  #544 (line in Coconut source)
    "olength64",  #545 (line in Coconut source)
    "omap",  #546 (line in Coconut source)
    "omapM",  #547 (line in Coconut source)
    "omapM_",  #548 (line in Coconut source)
    "onotElem",  #549 (line in Coconut source)
    "onull",  #550 (line in Coconut source)
    "oor",  #551 (line in Coconut source)
    "opoint",  #552 (line in Coconut source)
    "oproduct",  #553 (line in Coconut source)
    "osequence_",  #554 (line in Coconut source)
    "osum",  #555 (line in Coconut source)
    "otoList",  #556 (line in Coconut source)
    "otraverse",  #557 (line in Coconut source)
    "otraverse_",  #558 (line in Coconut source)
    "replaceElem",  #559 (line in Coconut source)
    "unsafeHead",  #560 (line in Coconut source)
    "unsafeLast"]  #561 (line in Coconut source)
