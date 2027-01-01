#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2ef177f

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Numeric/Probability/Object.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Probability.Object: choices that a distribution or a random action can be made
from, so that a process can be written once, for both.

    import prelude.Numeric.Probability.Distribution as Dist
    import prelude.Numeric.Probability.Object as Obj
    from prelude import do, pure

    @do
    async def walk(x: int) -> Dist.Dist[int]:       # or T.Any, for a Rnd too
        step = await Obj.uniform([-1, 1])
        return pure(x + step)

A type of your own can define __fromFrequencies__, a static method. Any other monad with random numbers
picks a value, and a transformer does what the monad inside of it does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

import prelude.Numeric.Probability.Distribution as _Dist  #20 (line in Coconut source)
from prelude.base.classes import asActionOf  #21 (line in Coconut source)
from prelude.base.classes import ByType  #21 (line in Coconut source)
from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.Numeric.Probability import Shape as _Shape  #23 (line in Coconut source)
from prelude.Numeric.Probability.Random import pick  #24 (line in Coconut source)


class Object(T.Protocol):  #27 (line in Coconut source)
    """
    class Monad obj => C prob obj | obj -> prob where
        fromFrequencies :: [(a, prob)] -> obj a
    """  #31 (line in Coconut source)
    @staticmethod  #32 (line in Coconut source)
    def __fromFrequencies__(xs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])], /) -> T.Any:  #33 (line in Coconut source)
        ...  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #33 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _from_at(xs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])], example: T.Any) -> T.Any:  #36 (line in Coconut source)

        _coconut_case_example_0 = example  #38 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__fromFrequencies__"):  #41 (line in Coconut source)
            return method(_coconut_case_example_0, "__fromFrequencies__")(xs)  #42 (line in Coconut source)
        # (a RandT has numbers of its own, whatever is inside of it)
        _coconut_case_example_1 = _coconut_sentinel  #44 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__") and not (defines)(_coconut_case_example_1, "__getRandomWith__"):  #47 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(fromFrequencies(xs))  #49 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #50 (line in Coconut source)
        return (asActionOf)(pick(_Dist.fromFreqs(xs)), _coconut_case_example_2)  #50 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 xs, example', {"xs": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any])]', "example": 'T.Any', "return": 'T.Any'})  #36 (line in Coconut source)
    def _from_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #38 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #38 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #38 (line in Coconut source)
                example = _coconut_match_set_name_example  #38 (line in Coconut source)
                if (defines)(example, "__fromFrequencies__"):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__fromFrequencies__"))(xs)  #42 (line in Coconut source)

                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #44 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_2  #44 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #44 (line in Coconut source)
                example = _coconut_match_set_name_example  #44 (line in Coconut source)
                if (defines)(example, "__lift__") and not (defines)(example, "__getRandomWith__"):  #47 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(fromFrequencies(xs))  #49 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #50 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #50 (line in Coconut source)
                example = _coconut_match_set_name_example  #50 (line in Coconut source)

                return _coconut_tail_call_of((asActionOf))(pick(_Dist.fromFreqs(xs)), example)  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_at', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




@_coconut_tco  #53 (line in Coconut source)
def fromFrequencies(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #53 (line in Coconut source)
    """
    fromFrequencies :: C prob obj => [(a, prob)] -> obj a
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("fromFrequencies", _coconut_partial(_from_at, list(xs)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFrequencies)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def shape(func: _Shape.Shape, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #60 (line in Coconut source)
    """
    shape :: (C prob obj, Fractional prob) => (prob -> prob) -> Spread obj a
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(fromFrequencies)(_Dist.shaped(func, xs))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shape)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def linear(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #67 (line in Coconut source)
    """
    linear :: (C prob obj, Fractional prob) => Spread obj a
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.linear, xs)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linear)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def uniform(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #74 (line in Coconut source)
    """
    uniform :: (C prob obj, Fractional prob) => Spread obj a
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.uniform, xs)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def negExp(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #81 (line in Coconut source)
    """
    negExp :: (C prob obj, Floating prob) => Spread obj a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.negExp, xs)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negExp)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def normal(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #88 (line in Coconut source)
    """
    normal :: (C prob obj, Floating prob) => Spread obj a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(shape)(_Shape.normal, xs)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normal)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def relative(ns: _coconut.typing.Iterable[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    relative :: (C prob obj, Floating prob) => [prob] -> Spread obj a
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(fromFrequencies)(zip(xs, ns))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relative)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def enum(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #102 (line in Coconut source)
    """
    enum :: (C prob obj, Floating prob) => [Int] -> Spread obj a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(relative)(ns, xs)  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #102 (line in Coconut source)
