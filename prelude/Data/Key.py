#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeff1f394

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Key.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Key (the keys package): structures whose values each have a key.

    lookup("a", {"a": 1}) == Just(1)
    zipWithKey((k, x, y) => k * (x + y), [1, 2, 3], [10, 20]) == [0, 22]

The keys are Data.Traversable.WithIndex's indices: the key in a mapping, the
position in a list, the index in an Array, the path from the root in a Tree,
and () in a Maybe. A function's keys are what it takes.

Zipping two structures gives what they both have, so two mappings are zipped at
the keys in both of them, and a list is as short as the shorter one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #16 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import _is_function  #19 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.classes import rebuild  #19 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import error  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iall  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iany  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import iconcatMap  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldlM  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldMap  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldr  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifoldrM  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import ifor_  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itoList  #30 (line in Coconut source)
from prelude.Data.Foldable.WithIndex import itraverse_  #30 (line in Coconut source)
from prelude.Data.Functor.Apply import MaybeApply  #42 (line in Coconut source)
from prelude.Data.Functor.Apply import ap1Right  #42 (line in Coconut source)
from prelude.Data.Functor.WithIndex import imap  #43 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #44 (line in Coconut source)
from prelude.Data.Semigroup.Traversable import _effect  #45 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import ifor  #46 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumL  #46 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import imapAccumR  #46 (line in Coconut source)
from prelude.Data.Traversable.WithIndex import itraverse  #46 (line in Coconut source)
from prelude.Data.Tree import Node  #47 (line in Coconut source)


# Keyed:


if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def mapWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #53 (line in Coconut source)
        """
    mapWithKey :: Keyed f => (Key f -> a -> b) -> f a -> f b
    """  #53 (line in Coconut source)

        _coconut_case_item_0 = xs  #58 (line in Coconut source)
        if _coconut.bool():  #58 (line in Coconut source)
            f = _coconut_sentinel  #58 (line in Coconut source)
            return lambda key: func(key, f(key))  #58 (line in Coconut source)
        _coconut_case_xs_0 = _coconut_sentinel  #59 (line in Coconut source)
        return imap(func, _coconut_case_xs_0)  #59 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Any', "return": 'T.Any'})  #53 (line in Coconut source)
    def mapWithKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    mapWithKey :: Keyed f => (Key f -> a -> b) -> f a -> f b
    """  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #58 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #58 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #58 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_1):  #58 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_1  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                func = _coconut_match_set_name_func  #58 (line in Coconut source)
                f = _coconut_match_set_name_f  #58 (line in Coconut source)

                return lambda key: func(key, f(key))  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #59 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #59 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #59 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                func = _coconut_match_set_name_func  #59 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #59 (line in Coconut source)

                return _coconut_tail_call_of(imap)(func, xs)  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapWithKey', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




@_coconut_tco  #62 (line in Coconut source)
def keyed(xs: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    keyed :: Keyed f => f a -> f (Key f, a)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(mapWithKey)((lambda k, x: (k, x)), xs)  #66 (line in Coconut source)


# Zip:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyed)  #62 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def zipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #72 (line in Coconut source)
        """
    zipWith :: Zip f => (a -> b -> c) -> f a -> f b -> f c
    -- for a type of your own, define a __zipWith__(self, func, other) method
    """  #72 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_xs_1 = xs  #78 (line in Coconut source)
        _coconut_case_ys_0 = ys  #78 (line in Coconut source)
        if (defines)(_coconut_case_xs_1, "__zipWith__"):  #82 (line in Coconut source)
            return method(_coconut_case_xs_1, "__zipWith__")(func, _coconut_case_ys_0)  #83 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #84 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #84 (line in Coconut source)
            return rebuild(  #84 (line in Coconut source)
                _coconut_case_xs_2, ((k, func(x, ys[k])) for k, x in _coconut_case_xs_2.items() if k in ys))  #85 (line in Coconut source)
        _coconut_case_item_1 = xs  #87 (line in Coconut source)
        _coconut_case_item_2 = ys  #87 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_xs_3 = _coconut_sentinel  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Node)  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Node)  #87 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_2))[0]  #87 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_2))[1]  #87 (line in Coconut source)
            return Node(  #87 (line in Coconut source)
                func(_coconut_case_x_0, _coconut_case_y_0), zipWith(_coconut_partial(zipWith, func), _coconut_case_xs_3, _coconut_case_ys_1))  #88 (line in Coconut source)
        _coconut_case_item_3 = xs  #90 (line in Coconut source)
        _coconut_case_item_4 = ys  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_xs_4 = _coconut_sentinel  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, NonEmpty)  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, NonEmpty)  #90 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(_coconut_case_item_4))[0]  #90 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.data_fields_tuple(_coconut.fields_of(NonEmpty)(_coconut_case_item_4))[1]  #90 (line in Coconut source)
            return NonEmpty(  #90 (line in Coconut source)
                func(_coconut_case_x_1, _coconut_case_y_1), zipWith(func, _coconut_case_xs_4, _coconut_case_ys_2))  #91 (line in Coconut source)
        _coconut_case_item_5 = xs  #93 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_case_ys_3 = _coconut_sentinel  #93 (line in Coconut source)
            return rebuild(_coconut_case_xs_5, map(func, _coconut_case_xs_5, _coconut_case_ys_3))  #93 (line in Coconut source)
        _coconut_case_xs_6 = _coconut_case_ys_4 = _coconut_sentinel  #94 (line in Coconut source)
        return liftA2(func, _coconut_case_xs_6, _coconut_case_ys_4)  #94 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #72 (line in Coconut source)
    def zipWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    zipWith :: Zip f => (a -> b -> c) -> f a -> f b -> f c
    -- for a type of your own, define a __zipWith__(self, func, other) method
    """  #72 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #78 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #78 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #78 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_6  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                func = _coconut_match_set_name_func  #78 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #78 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #78 (line in Coconut source)
                if (defines)(xs, "__zipWith__"):  #82 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__zipWith__"))(func, ys)  #83 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_1 = False  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #84 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #84 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_9  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _Mapping):  #84 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_8  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                func = _coconut_match_set_name_func  #84 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #84 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #84 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #84 (line in Coconut source)
                    xs, ((k, func(x, ys[k])) for k, x in xs.items() if k in ys))  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))) and (_coconut.isinstance(_coconut_match_temp_11, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))):  #87 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Node, 'Node', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Node, 'Node', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_12[1]  #87 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_13[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #87 (line in Coconut source)
                        _coconut_match_check_1 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Node, 'Node', 2, ())  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                func = _coconut_match_set_name_func  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #87 (line in Coconut source)

                return _coconut_tail_call_of(Node)(  #87 (line in Coconut source)
                    func(x, y), zipWith(_coconut_partial(zipWith, func), xs, ys))  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #90 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #90 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))) and (_coconut.isinstance(_coconut_match_temp_15, NonEmpty if TYPE_CHECKING or _coconut_type(NonEmpty) is _coconut_type else _coconut_checkable(NonEmpty))):  #90 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, NonEmpty, 'NonEmpty', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_16[1]  #90 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_17[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #90 (line in Coconut source)
                        _coconut_match_check_1 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, NonEmpty, 'NonEmpty', 2, ())  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                func = _coconut_match_set_name_func  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #90 (line in Coconut source)
                y = _coconut_match_set_name_y  #90 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #90 (line in Coconut source)

                return _coconut_tail_call_of(NonEmpty)(  #90 (line in Coconut source)
                    func(x, y), zipWith(func, xs, ys))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #93 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #93 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #93 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #93 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_20  #93 (line in Coconut source)
                if (_is_listlike)(_coconut_match_temp_19):  #93 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #93 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #93 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, map(func, xs, ys))  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #94 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #94 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #94 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_21  #94 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #94 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_23  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                func = _coconut_match_set_name_func  #94 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #94 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #94 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(func, xs, ys)  #94 (line in Coconut source)



        if not _coconut_match_check_1:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zipWith', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #72 (line in Coconut source)




@_coconut_tco  #97 (line in Coconut source)
def _is_listlike(xs: T.Any) -> bool:  #97 (line in Coconut source)
    """Whether xs is a sequence of its elements, and not a data type."""  #98 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        return (isinstance)(xs, _Sequence) and (not (_coconut.isinstance)(xs, tuple) or _is_plain_tuple(xs))  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(xs, _Sequence)  #99 (line in Coconut source)
        if not _coconut_tail_operand_0:  #99 (line in Coconut source)
            return _coconut_tail_operand_0  #99 (line in Coconut source)
        if not (_coconut.isinstance)(xs, tuple):  #99 (line in Coconut source)
            return True  #99 (line in Coconut source)
        return _coconut_tail_call_of(_is_plain_tuple)(xs)  #99 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_listlike)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def zip(xs: T.Any, ys: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    zip :: Zip f => f a -> f b -> f (a, b)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((lambda x, y: (x, y)), xs, ys)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def zap(fs: T.Any, xs: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    zap :: Zip f => f (a -> b) -> f a -> f b
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(zipWith)((lambda f, x: f(x)), fs, xs)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zap)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def zipWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    zipWithKey :: ZipWithKey f => (Key f -> a -> b -> c) -> f a -> f b -> f c
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(zap)(mapWithKey((lambda k, x: lambda y: func(k, x, y)), xs), ys)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithKey)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def zapWithKey(fs: T.Any, xs: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    zapWithKey :: ZipWithKey f => f (Key f -> a -> b) -> f a -> f b
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(zipWithKey)((lambda k, f, x: f(k, x)), fs, xs)  #127 (line in Coconut source)


# Lookup, Indexable, and Adjustable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zapWithKey)  #123 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def lookup(key: T.Any, xs: T.Any) -> Maybe[T.Any]:  #133 (line in Coconut source)
        """
    lookup :: Lookup f => Key f -> f a -> Maybe a
    """  #133 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #138 (line in Coconut source)
            _coconut_case_xs_7 = xs  #138 (line in Coconut source)
            return Just(_coconut_case_xs_7[key]) if key in _coconut_case_xs_7 else nothing  #138 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((key,)))  #139 (line in Coconut source)
        _coconut_case_item_6 = key  #139 (line in Coconut source)
        _coconut_case_item_7 = xs  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 0  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Node)  #139 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_7))[0]  #139 (line in Coconut source)
            return Just(_coconut_case_x_2)  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((key,)))  #140 (line in Coconut source)
        _coconut_case_item_8 = key  #140 (line in Coconut source)
        _coconut_case_item_9 = xs  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #140 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Node)  #140 (line in Coconut source)
            i = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            path = _coconut.list(_coconut_case_item_8)[1:]  #140 (line in Coconut source)
            _coconut_case_xs_8 = _coconut.data_fields_tuple(_coconut.fields_of(Node)(_coconut_case_item_9))[1]  #140 (line in Coconut source)
            return _lookup_below(tuple(path), lookup(i, _coconut_case_xs_8))  #140 (line in Coconut source)
        _coconut_case_item_10 = xs  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_key_0 = _coconut_case_xs_9 = _coconut_sentinel  #141 (line in Coconut source)
            return Just(_coconut_case_xs_9[_coconut_case_key_0]) if 0 <= _coconut_case_key_0 < len(_coconut_case_xs_9) else nothing  #141 (line in Coconut source)
        _coconut_case_item_11 = xs  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_key_1 = f = _coconut_sentinel  #142 (line in Coconut source)
            return Just(f(_coconut_case_key_1))  #142 (line in Coconut source)
        _coconut_case_key_2 = _coconut_case_xs_10 = _coconut_sentinel  #143 (line in Coconut source)
        return next((Just(x) for k, x in itoList(_coconut_case_xs_10) if k == _coconut_case_key_2), nothing)  #143 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 key, xs', {"key": 'T.Any', "xs": 'T.Any', "return": 'Maybe[T.Any]'})  #133 (line in Coconut source)
    def lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    lookup :: Lookup f => Key f -> f a -> Maybe a
    """  #133 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #133 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_sentinel  #133 (line in Coconut source)
        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #138 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #138 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_25  #138 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, _Mapping):  #138 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_26  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                key = _coconut_match_set_name_key  #138 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #138 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #138 (line in Coconut source)

                if key in xs:  #138 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(xs[key])  #138 (line in Coconut source)
                return nothing  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2:  #139 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #139 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 0) and (_coconut.isinstance(_coconut_match_temp_28, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node))):  #139 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_28, Node, 'Node', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_2 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #139 (line in Coconut source)
                        _coconut_match_check_2 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, Node, 'Node', 2, ())  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #139 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #139 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), Node(x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #140 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #140 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #140 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_29) >= 1) and ((not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_match_temp_30 or _coconut.isinstance(_coconut_match_temp_30, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)))):  #140 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_29[0]  #140 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Node, 'Node', 2) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #140 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_29[1:]  #140 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_31[1]  #140 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_32  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_2 = True  #140 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #140 (line in Coconut source)
                            _coconut_match_check_2 = None  #140 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_30, Node, 'Node', 2, ())  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                i = _coconut_match_set_name_i  #140 (line in Coconut source)
                path = _coconut_match_set_name_path  #140 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #140 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #140 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #140 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((i, *path), Node(_, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                return _coconut_tail_call_of(_lookup_below)(tuple(path), lookup(i, xs))  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #141 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #141 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_33  #141 (line in Coconut source)
                if (_is_listlike)(_coconut_match_temp_34):  #141 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                key = _coconut_match_set_name_key  #141 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #141 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                    key, = _coconut_match_iterators_0.finish((0,), key)  #141 (line in Coconut source)

                if 0 <= key < len(xs):  #141 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(xs[key])  #141 (line in Coconut source)
                return nothing  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #142 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #142 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_35  #142 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_36):  #142 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_36  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                key = _coconut_match_set_name_key  #142 (line in Coconut source)
                f = _coconut_match_set_name_f  #142 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                    key, = _coconut_match_iterators_0.finish((0,), key)  #142 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f(key))  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #143 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #143 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_37  #143 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_38  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                key = _coconut_match_set_name_key  #143 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #143 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                    key, = _coconut_match_iterators_0.finish((0,), key)  #143 (line in Coconut source)

                return next((Just(x) for k, x in itoList(xs) if k == key), nothing)  #143 (line in Coconut source)



        if not _coconut_match_check_2:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lookup', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #133 (line in Coconut source)




if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _lookup_below(path: T.Tuple[int, ...], subtree: Maybe[T.Any]) -> Maybe[T.Any]:  #146 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        if _coconut.isinstance(subtree, Just):  #148 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(subtree))[0]  #148 (line in Coconut source)
            return lookup(path, xs)  #148 (line in Coconut source)
        return nothing  #149 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('2 path, subtree', {"path": 'T.Tuple[int, ...]', "subtree": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #146 (line in Coconut source)
    def _lookup_below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        if not _coconut_match_check_3:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #148 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_40[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_3 = True  #148 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #148 (line in Coconut source)
                        _coconut_match_check_3 = None  #148 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #148 (line in Coconut source)
            if _coconut_match_check_3:  #148 (line in Coconut source)
                path = _coconut_match_set_name_path  #148 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #148 (line in Coconut source)

                return _coconut_tail_call_of(lookup)(path, xs)  #148 (line in Coconut source)

        if not _coconut_match_check_3:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_3 = True  #149 (line in Coconut source)
            if _coconut_match_check_3:  #149 (line in Coconut source)

                return nothing  #149 (line in Coconut source)



        if not _coconut_match_check_3:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lookup_below', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #146 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def index(xs: T.Any, key: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    index :: Indexable f => f a -> Key f -> a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_found)(key, lookup(key, xs))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #152 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _found(key: T.Any, found: Maybe[T.Any]) -> T.Any:  #159 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #161 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #161 (line in Coconut source)
            return x  #161 (line in Coconut source)
        return error(f"Data.Key.index: there's nothing at {key!r}")  #162 (line in Coconut source)


else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('2 key, found', {"key": 'T.Any', "found": 'Maybe[T.Any]', "return": 'T.Any'})  #159 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_4:  #161 (line in Coconut source)
            if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #161 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_4 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #161 (line in Coconut source)
                        _coconut_match_check_4 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_41, Just, 'Just', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return x  #161 (line in Coconut source)

        if not _coconut_match_check_4:  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_4 = True  #162 (line in Coconut source)
            if _coconut_match_check_4:  #162 (line in Coconut source)
                key = _coconut_match_set_name_key  #162 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Data.Key.index: there's nothing at {key!r}")  #162 (line in Coconut source)



        if not _coconut_match_check_4:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #159 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def lookupDefault(key: T.Any, xs: T.Any) -> Maybe[T.Any]:  #165 (line in Coconut source)
    """
    lookupDefault :: Indexable f => Key f -> f a -> Maybe a
    -- index, for a structure that has something at every key
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(Just)(index(xs, key))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupDefault)  #165 (line in Coconut source)


if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def adjust(func: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, xs: T.Any) -> T.Any:  #173 (line in Coconut source)
        """
    adjust :: Adjustable f => (a -> a) -> Key f -> f a -> f a
    -- changes what's at a key, if there's anything there
    """  #173 (line in Coconut source)

        _coconut_case_item_12 = xs  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            f = _coconut_sentinel  #179 (line in Coconut source)
            return lambda k: func(f(k)) if k == key else f(k)  #179 (line in Coconut source)
        _coconut_case_xs_11 = _coconut_sentinel  #180 (line in Coconut source)
        return mapWithKey((lambda k, x: func(x) if k == key else x), _coconut_case_xs_11)  #180 (line in Coconut source)


else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 func, key, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "key": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #173 (line in Coconut source)
    def adjust(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """
    adjust :: Adjustable f => (a -> a) -> Key f -> f a -> f a
    -- changes what's at a key, if there's anything there
    """  #173 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #173 (line in Coconut source)
        if not _coconut_match_check_5:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #179 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #179 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #179 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_43  #179 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_44  #179 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_45):  #179 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_45  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_5 = True  #179 (line in Coconut source)
            if _coconut_match_check_5:  #179 (line in Coconut source)
                func = _coconut_match_set_name_func  #179 (line in Coconut source)
                key = _coconut_match_set_name_key  #179 (line in Coconut source)
                f = _coconut_match_set_name_f  #179 (line in Coconut source)

                return lambda k: func(f(k)) if k == key else f(k)  #179 (line in Coconut source)

        if not _coconut_match_check_5:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #180 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #180 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #180 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_46  #180 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_47  #180 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_48  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_5 = True  #180 (line in Coconut source)
            if _coconut_match_check_5:  #180 (line in Coconut source)
                func = _coconut_match_set_name_func  #180 (line in Coconut source)
                key = _coconut_match_set_name_key  #180 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #180 (line in Coconut source)

                return _coconut_tail_call_of(mapWithKey)((lambda k, x: func(x) if k == key else x), xs)  #180 (line in Coconut source)



        if _coconut_match_check_5 is False:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def adjust', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)




@_coconut_tco  #183 (line in Coconut source)
def replace(key: T.Any, x: T.Any, xs: T.Any) -> T.Any:  #183 (line in Coconut source)
    """
    replace :: Adjustable f => Key f -> a -> f a -> f a
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), key, xs)  #187 (line in Coconut source)


# FoldableWithKey:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #183 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def toKeyedList(xs: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #193 (line in Coconut source)
    """
    toKeyedList :: FoldableWithKey t => t a -> [(Key t, a)]
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(itoList)(xs)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toKeyedList)  #193 (line in Coconut source)


foldMapWithKey = ifoldMap  #200 (line in Coconut source)
foldrWithKey = ifoldr  #201 (line in Coconut source)


def foldlWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, xs: T.Any) -> T.Any:  #204 (line in Coconut source)
    """
    foldlWithKey :: FoldableWithKey t => (b -> Key t -> a -> b) -> b -> t a -> b
    """  #207 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(func(acc, k, y)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        @_coconut_tco  #208 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #208 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #208 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #208 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #208 (line in Coconut source)
                acc = _coconut.unmatched  #208 (line in Coconut source)
                k = _coconut.unmatched  #208 (line in Coconut source)
                y = _coconut.unmatched  #208 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #208 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_args[1]  #208 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 2)):  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_49[0]  #208 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_49[1]  #208 (line in Coconut source)
            if _coconut_match_kwargs:  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (k, y))', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #208 (line in Coconut source)
            k = _coconut_match_set_name_k  #208 (line in Coconut source)
            y = _coconut_match_set_name_y  #208 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #208 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (k, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)
            return _coconut_tail_call_of(func)(acc, k, y)  #208 (line in Coconut source)

    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(func(acc, k, y)) for [k, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), itoList(xs), x)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #204 (line in Coconut source)


foldrWithKey_ = foldrWithKey  #211 (line in Coconut source)
foldlWithKey_ = foldlWithKey  #212 (line in Coconut source)
foldrWithKeyM = ifoldrM  #213 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def foldlWithKeyM(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, xs: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    foldlWithKeyM :: (FoldableWithKey t, Monad m) => (b -> Key t -> a -> m b) -> b -> t a -> m b
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(ifoldlM)((lambda k, acc, y: func(acc, k, y)), x, xs)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKeyM)  #216 (line in Coconut source)


traverseWithKey_ = itraverse_  #223 (line in Coconut source)
forWithKey_ = ifor_  #224 (line in Coconut source)
mapWithKeyM_ = itraverse_  #225 (line in Coconut source)
forWithKeyM_ = ifor_  #226 (line in Coconut source)
concatMapWithKey = iconcatMap  #227 (line in Coconut source)
anyWithKey = iany  #228 (line in Coconut source)
allWithKey = iall  #229 (line in Coconut source)


def findWithKey(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #232 (line in Coconut source)
    """
    findWithKey :: FoldableWithKey t => (Key t -> a -> Bool) -> t a -> Maybe a
    """  #235 (line in Coconut source)
    return next((Just(x) for k, x in itoList(xs) if pred(k, x)), nothing)  #236 (line in Coconut source)


# TraversableWithKey:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithKey)  #232 (line in Coconut source)


traverseWithKey = itraverse  #242 (line in Coconut source)
mapWithKeyM = itraverse  #243 (line in Coconut source)
forWithKey = ifor  #244 (line in Coconut source)
forWithKeyM = ifor  #245 (line in Coconut source)
mapAccumWithKeyL = imapAccumL  #246 (line in Coconut source)
mapAccumWithKeyR = imapAccumR  #247 (line in Coconut source)
mapWithKeyDefault = imap  #248 (line in Coconut source)
foldMapWithKeyDefault = ifoldMap  #249 (line in Coconut source)


# For what isn't empty:


def foldMapWithKey1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #255 (line in Coconut source)
    """
    foldMapWithKey1 :: (FoldableWithKey1 t, Semigroup m) => (Key t -> a -> m) -> t a -> m
    """  #258 (line in Coconut source)
    return reduce(mappend, [func(k, x) for k, x in itoList(xs)])  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey1)  #255 (line in Coconut source)


foldMapWithKeyDefault1 = foldMapWithKey1  #262 (line in Coconut source)
foldMapWithKey1Default = foldMapWithKey1  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def traverseWithKey1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #266 (line in Coconut source)
    """
    traverseWithKey1 :: (TraversableWithKey1 t, Apply f) => (Key t -> a -> f b) -> t a -> f (t b)
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(_effect)(  #270 (line in Coconut source)
        "traverseWithKey1",  #271 (line in Coconut source)
        (asTypeOf)(itraverse((lambda k, x: MaybeApply(Left(func(k, x)))), xs), MaybeApply(  #272 (line in Coconut source)
            Right(None))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey1)  #266 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def traverseWithKey1_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #278 (line in Coconut source)
    """
    traverseWithKey1_ :: (FoldableWithKey1 t, Apply f) => (Key t -> a -> f b) -> t a -> f ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), reduce(ap1Right, [func(k, x) for k, x in itoList(xs)]))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey1_)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def forWithKey1_(xs: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #285 (line in Coconut source)
    """
    forWithKey1_ :: (FoldableWithKey1 t, Apply f) => t a -> (Key t -> a -> f b) -> f ()
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(traverseWithKey1_)(func, xs)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forWithKey1_)  #285 (line in Coconut source)


_coconut_op_U21 = index  #293 (line in Coconut source)


__all__ = ["_coconut_op_U21",  #296 (line in Coconut source)
    "mapWithKey",  #298 (line in Coconut source)
    "keyed",  #299 (line in Coconut source)
    "zipWith",  #300 (line in Coconut source)
    "zip",  #301 (line in Coconut source)
    "zap",  #302 (line in Coconut source)
    "zipWithKey",  #303 (line in Coconut source)
    "zapWithKey",  #304 (line in Coconut source)
    "lookup",  #305 (line in Coconut source)
    "index",  #306 (line in Coconut source)
    "lookupDefault",  #307 (line in Coconut source)
    "adjust",  #308 (line in Coconut source)
    "replace",  #309 (line in Coconut source)
    "toKeyedList",  #310 (line in Coconut source)
    "foldMapWithKey",  #311 (line in Coconut source)
    "foldrWithKey",  #312 (line in Coconut source)
    "foldlWithKey",  #313 (line in Coconut source)
    "foldrWithKey_",  #314 (line in Coconut source)
    "foldlWithKey_",  #315 (line in Coconut source)
    "foldrWithKeyM",  #316 (line in Coconut source)
    "foldlWithKeyM",  #317 (line in Coconut source)
    "traverseWithKey_",  #318 (line in Coconut source)
    "forWithKey_",  #319 (line in Coconut source)
    "mapWithKeyM_",  #320 (line in Coconut source)
    "forWithKeyM_",  #321 (line in Coconut source)
    "concatMapWithKey",  #322 (line in Coconut source)
    "anyWithKey",  #323 (line in Coconut source)
    "allWithKey",  #324 (line in Coconut source)
    "findWithKey",  #325 (line in Coconut source)
    "traverseWithKey",  #326 (line in Coconut source)
    "mapWithKeyM",  #327 (line in Coconut source)
    "forWithKey",  #328 (line in Coconut source)
    "forWithKeyM",  #329 (line in Coconut source)
    "mapAccumWithKeyL",  #330 (line in Coconut source)
    "mapAccumWithKeyR",  #331 (line in Coconut source)
    "mapWithKeyDefault",  #332 (line in Coconut source)
    "foldMapWithKeyDefault",  #333 (line in Coconut source)
    "foldMapWithKey1",  #334 (line in Coconut source)
    "foldMapWithKeyDefault1",  #335 (line in Coconut source)
    "foldMapWithKey1Default",  #336 (line in Coconut source)
    "traverseWithKey1",  #337 (line in Coconut source)
    "traverseWithKey1_",  #338 (line in Coconut source)
    "forWithKey1_"]  #339 (line in Coconut source)
