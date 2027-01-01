#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x571a365f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/OpenApi/Operation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.Operation: changing the operations of an API, all of them or only
some, which optics from Control.Lens choose.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.Control.Lens import over  #10 (line in Coconut source)
from prelude.Control.Lens import traversal  #10 (line in Coconut source)
from prelude.Control.Lens import Traversal  #10 (line in Coconut source)
from prelude.Data.OpenApi.Declare import Declare  #11 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  #11 (line in Coconut source)
from prelude.Data.OpenApi.Internal import MediaTypeObject  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApi  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Operation  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import PathItem  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Ref  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Response  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  #12 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Tag  #12 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchemaRef  #22 (line in Coconut source)

_METHODS = ("get", "put", "post", "delete", "options", "head_", "patch", "trace")  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _methods_of(names: _coconut.typing.Sequence[str], func: _coconut.typing.Callable[[T.Any], T.Any], item: PathItem) -> T.Any:  #27 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #28 (line in Coconut source)
        lambda changed: item._replace(**changed),  #29 (line in Coconut source)
        traverse(func, {name: getattr(item, name) for name in names if getattr(item, name) is not None}))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_methods_of)  #27 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _paths(func: _coconut.typing.Callable[[str, PathItem], T.Any], api: OpenApi) -> T.Any:  #33 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda new: (path, new), func(path, item))) for [path, item] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #34 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #34 (line in Coconut source)
                _coconut_match_set_name_item = _coconut.unmatched  #34 (line in Coconut source)
                path = _coconut.unmatched  #34 (line in Coconut source)
                item = _coconut.unmatched  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, item))', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, item))', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #34 (line in Coconut source)
            _coconut_match_set_name_item = _coconut_match_temp_0[1]  #34 (line in Coconut source)
            if _coconut_match_kwargs:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((path, item))', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)
            path = _coconut_match_set_name_path  #34 (line in Coconut source)
            item = _coconut_match_set_name_item  #34 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #34 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, item))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda new: (path, new), func(path, item))  #34 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #34 (line in Coconut source)
        lambda changed: api._replace(paths=frozendict(changed)),  #35 (line in Coconut source)
        traverse((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda new: (path, new), func(path, item))) for [path, item] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(api.paths.items())))  #34 (line in Coconut source)


#: allOperations :: Traversal' OpenApi Operation
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #33 (line in Coconut source)


allOperations: Traversal = traversal(  #40 (line in Coconut source)
    lambda func, api: _paths(lambda _, item: _methods_of(_METHODS, func, item), api))  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def operationsOf(sub: OpenApi) -> Traversal:  #45 (line in Coconut source)
    """
    operationsOf :: OpenApi -> Traversal' OpenApi Operation
    -- only those at the paths, and with the methods, that sub has
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(traversal)(  #50 (line in Coconut source)
        lambda func, api: _paths(  #51 (line in Coconut source)
            lambda path, item: _operations_in(sub.paths.get(path), func, item), api))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(operationsOf)  #45 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _operations_in(sub: _coconut.typing.Optional[PathItem], func: _coconut.typing.Callable[[T.Any], T.Any], item: PathItem) -> T.Any:  #57 (line in Coconut source)

        if sub is None:  #59 (line in Coconut source)
            return pure(item)  #59 (line in Coconut source)
        return _methods_of(  #60 (line in Coconut source)
            [name for name in _METHODS if getattr(sub, name) is not None], func, item)  #61 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 sub, func, item', {"sub": '_coconut.typing.Optional[PathItem]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "item": 'PathItem', "return": 'T.Any'})  #57 (line in Coconut source)
    def _operations_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                if _coconut_match_args[0] is None:  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #59 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_1  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                item = _coconut_match_set_name_item  #59 (line in Coconut source)

                return _coconut_tail_call_of(pure)(item)  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("sub" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sub")  #60 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #60 (line in Coconut source)
                _coconut_match_set_name_sub = _coconut_match_temp_2  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #60 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_4  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                sub = _coconut_match_set_name_sub  #60 (line in Coconut source)
                func = _coconut_match_set_name_func  #60 (line in Coconut source)
                item = _coconut_match_set_name_item  #60 (line in Coconut source)

                return _coconut_tail_call_of(_methods_of)(  #60 (line in Coconut source)
                    [name for name in _METHODS if getattr(sub, name) is not None], func, item)  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operations_in', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def prependPath(path: str, api: OpenApi) -> OpenApi:  #65 (line in Coconut source)
    """
    prependPath :: FilePath -> OpenApi -> OpenApi
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(api._replace)(paths=frozendict({  #69 (line in Coconut source)
        "/" + "/".join([part for part in (path.strip("/"), old.strip("/")) if part]): item  #70 (line in Coconut source)
        for old, item in api.paths.items()}))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependPath)  #65 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def applyTags(tags: _coconut.typing.Sequence[Tag], api: OpenApi) -> OpenApi:  #75 (line in Coconut source)
    """
    applyTags :: [Tag] -> OpenApi -> OpenApi
    -- to every operation
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(applyTagsFor)(allOperations, tags, api)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTags)  #75 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def applyTagsFor(ops: Traversal, tags: _coconut.typing.Sequence[Tag], api: OpenApi) -> OpenApi:  #83 (line in Coconut source)
    """
    applyTagsFor :: Traversal' OpenApi Operation -> [Tag] -> OpenApi -> OpenApi
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(((lambda tagged: tagged._replace(tags=_with_new(api.tags, tags)))))(over(ops, lambda op: op._replace(tags=_with_new(op.tags, [tag.name for tag in tags])), api))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTagsFor)  #83 (line in Coconut source)


def _with_new(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #92 (line in Coconut source)
    return [*xs, *(y for y in ys if y not in xs)]  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_new)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def declareResponse(ctype: str, tp: T.Any) -> Declare[Response]:  #97 (line in Coconut source)
    """
    declareResponse :: ToSchema a => MediaType -> Proxy a -> Declare (Definitions Schema) Response
    -- such as declareResponse("application/json", Problem)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #102 (line in Coconut source)
        lambda found: Response(content=_coconut_frozendict({ctype: MediaTypeObject(found)})),  #103 (line in Coconut source)
        declareSchemaRef(tp))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareResponse)  #97 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def setResponse(code: int, res: Declare[Response], api: OpenApi) -> OpenApi:  #107 (line in Coconut source)
    """
    setResponse :: HttpStatusCode -> Declare (Definitions Schema) Response -> OpenApi -> OpenApi
    -- what every operation answers with this status
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(setResponseFor)(allOperations, code, res, api)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponse)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setResponseWith(  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[Response, Response], Response],  #116 (line in Coconut source)
    code: int,  #117 (line in Coconut source)
    res: Declare[Response],  #118 (line in Coconut source)
    api: OpenApi  #119 (line in Coconut source)
    ) -> OpenApi:  #120 (line in Coconut source)
    """
    setResponseWith :: (Response -> Response -> Response) -> HttpStatusCode -> Declare (Definitions Schema) Response -> OpenApi -> OpenApi
    -- where func combines the old one, if there is one, with the new
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(setResponseForWith)(allOperations, func, code, res, api)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseWith)  #115 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def setResponseFor(  #128 (line in Coconut source)
    ops: Traversal,  #129 (line in Coconut source)
    code: int,  #130 (line in Coconut source)
    res: Declare[Response],  #131 (line in Coconut source)
    api: OpenApi  #132 (line in Coconut source)
    ) -> OpenApi:  #133 (line in Coconut source)
    """
    setResponseFor :: Traversal' OpenApi Operation -> HttpStatusCode -> Declare (Definitions Schema) Response -> OpenApi -> OpenApi
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(setResponseForWith)(ops, lambda _, new: new, code, res, api)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseFor)  #128 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def setResponseForWith(  #140 (line in Coconut source)
    ops: Traversal,  #141 (line in Coconut source)
    func: _coconut.typing.Callable[[Response, Response], Response],  #142 (line in Coconut source)
    code: int,  #143 (line in Coconut source)
    res: Declare[Response],  #144 (line in Coconut source)
    api: OpenApi  #145 (line in Coconut source)
    ) -> OpenApi:  #146 (line in Coconut source)
    """
    setResponseForWith :: Traversal' OpenApi Operation -> (Response -> Response -> Response) -> HttpStatusCode -> Declare (Definitions Schema) Response -> OpenApi -> OpenApi
    """  #149 (line in Coconut source)
    definitions, new = runDeclare(res)  #150 (line in Coconut source)

    @_coconut_tco  #152 (line in Coconut source)
    def change(op: Operation) -> Operation:  #152 (line in Coconut source)
        old = _response(op.responses.responses.get(code), api)  #153 (line in Coconut source)
        return _coconut_tail_call_of(op._replace)(responses=op.responses._replace(responses=frozendict({  #154 (line in Coconut source)
            **op.responses.responses, code: new if old is None else func(old, new)})))  #155 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"Operation": lambda: Operation})  #152 (line in Coconut source)


    return _coconut_tail_call_of(withDefinitions)(definitions, over(ops, change, api))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseForWith)  #140 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _response(found: _coconut.typing.Union[Ref, Response, None], api: OpenApi) -> _coconut.typing.Optional[Response]:  #161 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut.isinstance(found, Ref):  #163 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(found))[0]  #163 (line in Coconut source)
            return api.components.responses.get(name)  #163 (line in Coconut source)
        return found  #164 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 found, api', {"found": '_coconut.typing.Union[Ref, Response, None]', "api": 'OpenApi', "return": '_coconut.typing.Optional[Response]'})  #161 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #161 (line in Coconut source)
        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("api" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("api")  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref)):  #163 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    _coconut_match_set_name_api = _coconut_match_temp_6  #163 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #163 (line in Coconut source)
                        _coconut_match_check_1 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Ref, 'Ref', 2, ())  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                name = _coconut_match_set_name_name  #163 (line in Coconut source)
                api = _coconut_match_set_name_api  #163 (line in Coconut source)

                return _coconut_tail_call_of(api.components.responses.get)(name)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                found = _coconut_match_set_name_found  #164 (line in Coconut source)

                return found  #164 (line in Coconut source)



        if not _coconut_match_check_1:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #161 (line in Coconut source)




@_coconut_tco  #167 (line in Coconut source)
def withDefinitions(definitions: T.Mapping[str, Schema], api: OpenApi) -> OpenApi:  #167 (line in Coconut source)
    """The API with these schemas too, among its components."""  #168 (line in Coconut source)
    return _coconut_tail_call_of(api._replace)(components=api.components._replace(schemas=frozendict({  #169 (line in Coconut source)
        **definitions, **api.components.schemas})))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefinitions)  #167 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "allOperations",  #175 (line in Coconut source)
    "operationsOf",  #176 (line in Coconut source)
    "applyTags",  #177 (line in Coconut source)
    "applyTagsFor",  #178 (line in Coconut source)
    "setResponse",  #179 (line in Coconut source)
    "setResponseWith",  #180 (line in Coconut source)
    "setResponseFor",  #181 (line in Coconut source)
    "setResponseForWith",  #182 (line in Coconut source)
    "prependPath",  #183 (line in Coconut source)
    "declareResponse"]  #184 (line in Coconut source)
