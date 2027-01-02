#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe1b1ad36

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/Falsify/GenDefault/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.GenDefault: generators for types.

    from prelude.Test.Falsify import Std, genDefault

    genDefault(Std, Maybe[(int; bool)])

Haskell's instances of GenDefault each belong to a tag, so that a program can
have several for the same type. Here a tag is a value that holds its instances,
a function for each type that makes a generator, given the tag and the type's
arguments. To make one from another, give it more of them:

    Small = Std.instance(
        int, (tag) => viaRange(Range.inclusive((0, 10)))
    ).instance(
        Bag, (tag, a) => viaList(tag, Bag, a, 0, 5)
    )
    genDefault(Small, Bag[int])

Any data type with annotated fields, and any union of them, has one already
(viaGeneric), and a type can have its own, as a __genDefault__ static method.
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.classes import liftA2  #26 (line in Coconut source)
from prelude.base.enum import maxBound  #27 (line in Coconut source)
from prelude.base.enum import minBound  #27 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.Test.Falsify.Internal.Compound import list as _list_of  #29 (line in Coconut source)
from prelude.Test.Falsify.Internal.Compound import oneof  #29 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #30 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import _Pure  #30 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import delay  #30 (line in Coconut source)
from prelude.Test.Falsify.Internal.Simple import inRange  #31 (line in Coconut source)
import prelude.Test.Falsify.Range as Range  #32 (line in Coconut source)
from prelude.typevars import TypeForm  #33 (line in Coconut source)
from prelude.util import _union_variants  #34 (line in Coconut source)
from prelude.util import field_types  #34 (line in Coconut source)
from prelude.util import type_parts  #34 (line in Coconut source)


class GenDefault(_coconut.NamedTuple("GenDefault", [("instances", 'T.Mapping[T.Any, _coconut.typing.Callable[..., Gen[T.Any]]]')])):  #37 (line in Coconut source)
    """
    class GenDefault tag a where
        genDefault :: Proxy tag -> Gen a
    -- a tag, with how to make a generator for each type that it has one for
    """  #42 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('instances',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        instances: T.Mapping[T.Any, _coconut.typing.Callable[..., Gen[T.Any]]]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instances,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls, instances: T.Mapping[T.Any, _coconut.typing.Callable[..., Gen[T.Any]]]=frozendict()):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (instances,))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #37 (line in Coconut source)
        _field_defaults = {"instances": __new__.__defaults__[0]}  #37 (line in Coconut source)

    def instance(self, tp: T.Any, make: _coconut.typing.Callable[..., Gen[T.Any]]) -> GenDefault:  #44 (line in Coconut source)
        """The tag with an instance for tp, in place of any that it had."""  #45 (line in Coconut source)
        return GenDefault(frozendict({**self.instances, tp: make}))  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instances',))  #46 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def genDefault(tag: GenDefault, tp: TypeForm[_coconut_typevar_A_0]) -> Gen[_coconut_typevar_A_0]:  #49 (line in Coconut source)
    """
    genDefault :: GenDefault tag a => Proxy tag -> Gen a
    """  #52 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #54 (line in Coconut source)


    return _coconut_tail_call_of(_instance)(tag, _coconut_where_origin_0, _coconut_where_args_0, tp)  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genDefault)  #49 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _instance(tag: GenDefault, origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen[T.Any]:  #57 (line in Coconut source)
        """The generator for a type, given its origin and arguments."""  #57 (line in Coconut source)

        _coconut_case_origin_0 = origin  #65 (line in Coconut source)
        if _coconut_case_origin_0 in tag.instances:  #65 (line in Coconut source)
            return (tag.instances[  #65 (line in Coconut source)
                _coconut_case_origin_0](tag, *args))  #66 (line in Coconut source)
        _coconut_case_origin_1 = origin  #68 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__genDefault__"):  #68 (line in Coconut source)
            return (method(_coconut_case_origin_1, "__genDefault__")(tag, *args))  #69 (line in Coconut source)
        if origin is None:  #71 (line in Coconut source)
            return genDefault(tag, type(None))  #71 (line in Coconut source)
        if _coconut.bool():  #72 (line in Coconut source)
            return oneof([genDefault(tag, a) for a in args])  #72 (line in Coconut source)
        return viaGeneric(tag, tp)  #73 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 tag, origin, args, tp', {"tag": 'GenDefault', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Gen[T.Any]'})  #57 (line in Coconut source)
    def _instance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """The generator for a type, given its origin and arguments."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tag" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #65 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #65 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #65 (line in Coconut source)
                args = _coconut_match_set_name_args  #65 (line in Coconut source)
                if origin in tag.instances:  #65 (line in Coconut source)

                    return _coconut_tail_call_of(tag.instances[origin])(tag, *args)  #66 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tag" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #68 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #68 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #68 (line in Coconut source)
                args = _coconut_match_set_name_args  #68 (line in Coconut source)
                if (defines)(origin, "__genDefault__"):  #68 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__genDefault__"))(tag, *args)  #69 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut_match_check_0 = False  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tag" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                if _coconut_match_args[1] is None:  #71 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_args[0]  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #71 (line in Coconut source)

                return _coconut_tail_call_of(genDefault)(tag, type(None))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tag" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #72 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #72 (line in Coconut source)
                args = _coconut_match_set_name_args  #72 (line in Coconut source)

                return _coconut_tail_call_of(oneof)([genDefault(tag, a) for a in args])  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("tag" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("tp" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tp")  #73 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #73 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #73 (line in Coconut source)

                return _coconut_tail_call_of(viaGeneric)(tag, tp)  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _instance', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def viaTag(other: GenDefault, tp: TypeForm[_coconut_typevar_A_1]) -> Gen[_coconut_typevar_A_1]:  #76 (line in Coconut source)
    """
    newtype ViaTag tag' a = ViaTag {unViaTag :: a}
    -- another tag's instance
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(genDefault)(other, tp)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaTag)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def viaRange(r: Range.Range[_coconut_typevar_A_2]) -> Gen[_coconut_typevar_A_2]:  #84 (line in Coconut source)
    """A value from a range (see inRange)."""  #85 (line in Coconut source)
    return _coconut_tail_call_of(inRange)(r)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaRange)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", bound='int', infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def viaIntegral(tp: type[_coconut_typevar_A_3]) -> Gen[_coconut_typevar_A_3]:  #89 (line in Coconut source)
    """
    newtype ViaIntegral a = ViaIntegral {unViaIntegral :: a}
    -- any number of the type, shrinking towards 0
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(inRange)(Range.uniform(tp))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaIntegral)  #89 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def viaEnum(tp: TypeForm[_coconut_typevar_A_4]) -> Gen[_coconut_typevar_A_4]:  #97 (line in Coconut source)
    """
    newtype ViaEnum a = ViaEnum {unViaEnum :: a}
    -- any value of a type that's Enum and Bounded, shrinking towards the first
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(inRange)(Range.enum((minBound(tp), maxBound(tp))))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaEnum)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def viaList(  #105 (line in Coconut source)
    tag: GenDefault,  #106 (line in Coconut source)
    fromList: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any],  #107 (line in Coconut source)
    elem: T.Any,  #108 (line in Coconut source)
    least: int,  #109 (line in Coconut source)
    most: int  #110 (line in Coconut source)
    ) -> Gen[T.Any]:  #111 (line in Coconut source)
    """
    newtype ViaList l (mn :: Nat) (mx :: Nat) = ViaList {unViaList :: l}
    -- what fromList makes of a list of elems, which has from least to most
    --  of them
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_list_of(Range.inclusive((least, most)), genDefault(tag, elem)).__fmap__)(fromList)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaList)  #105 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def viaString(  #120 (line in Coconut source)
    tag: GenDefault,  #121 (line in Coconut source)
    fromString: _coconut.typing.Callable[[str], T.Any],  #122 (line in Coconut source)
    least: int,  #123 (line in Coconut source)
    most: int  #124 (line in Coconut source)
    ) -> Gen[T.Any]:  #125 (line in Coconut source)
    """
    newtype ViaString s (mn :: Nat) (mx :: Nat) = ViaString {unViaString :: s}
    -- viaList, for text, of what the tag has for Char
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(viaList)(tag, _coconut_base_compose("".join, (fromString, 0, False)), Char, least, most)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaString)  #120 (line in Coconut source)


class Char():  #133 (line in Coconut source)
    """The type that the characters of a str have an instance for."""  #134 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def viaGeneric(tag: GenDefault, tp: TypeForm[_coconut_typevar_A_5]) -> Gen[_coconut_typevar_A_5]:  #137 (line in Coconut source)
    """
    newtype ViaGeneric tag a = ViaGeneric {unViaGeneric :: a}
    -- any of a type's constructors, shrinking towards the first, with values
    --  of its fields' types
    """  #142 (line in Coconut source)
    origin, args = type_parts(tp)  #143 (line in Coconut source)
    constructors = _union_variants(origin) if (_coconut.isinstance)(origin, type) else ()  #144 (line in Coconut source)
    if not constructors and not (hasattr)(origin, "_fields"):  #145 (line in Coconut source)
        raise TypeError("no GenDefault instance for " + repr(tp))  #146 (line in Coconut source)
    if constructors:  #149 (line in Coconut source)
        return _coconut_tail_call_of(oneof)([  #147 (line in Coconut source)
            _constructor(tag, con, args, origin) for con in constructors or (origin,)])  #148 (line in Coconut source)
    return _coconut_tail_call_of(_constructor)(tag, origin, args, origin)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaGeneric)  #137 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _constructor(  #152 (line in Coconut source)
    tag: GenDefault,  #153 (line in Coconut source)
    con: T.Any,  #154 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #155 (line in Coconut source)
    owner: T.Any  #156 (line in Coconut source)
    ) -> Gen[T.Any]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(_tuple_of([  #158 (line in Coconut source)
        delay(_coconut_partial(genDefault, tag, tp)) for tp in field_types(con, args, owner).values()  #159 (line in Coconut source)
        ]).__fmap__)(lambda xs: con(*xs))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #152 (line in Coconut source)


def _tuple_of(gens: _coconut.typing.Sequence[Gen[T.Any]]) -> Gen[T.Any]:  #163 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_lambda_0 = (lambda xs, x: ((*xs, x)))  #165 (line in Coconut source)
    else:  #165 (line in Coconut source)
        def _coconut_lambda_0(xs, x):  #165 (line in Coconut source)
            return (*xs, x)  #165 (line in Coconut source)

    return reduce(  #164 (line in Coconut source)
        _coconut_lambda_partial(liftA2, ((lambda xs, x: ((*xs, x))) if TYPE_CHECKING else _coconut_lambda_0)), gens, _Pure(()))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_of)  #163 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "GenDefault",  #170 (line in Coconut source)
    "genDefault",  #171 (line in Coconut source)
    "viaTag",  #172 (line in Coconut source)
    "viaRange",  #173 (line in Coconut source)
    "viaIntegral",  #174 (line in Coconut source)
    "viaEnum",  #175 (line in Coconut source)
    "viaList",  #176 (line in Coconut source)
    "viaString",  #177 (line in Coconut source)
    "viaGeneric",  #178 (line in Coconut source)
    "Char"]  #179 (line in Coconut source)
