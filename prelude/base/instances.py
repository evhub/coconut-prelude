#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd59a9d40

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Instances: looking up the dunder methods that implement type classes, on the
types that define them or in instances declared for them with @instance.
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



import types as _types  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import functools as _functools  #8 (line in Coconut source)


#: the methods of the instances declared with @instance, as {type: {name: method}}
_instances: T.Dict[type, T.Dict[str, T.Any]] = {}  #12 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #12 (line in Coconut source)

_STATIC = (staticmethod, classmethod)  #14 (line in Coconut source)

#: what types with arguments, such as Maybe[int] and list[int], are instances of
_ALIASES = (type(T.List[int]), _types.GenericAlias)  #17 (line in Coconut source)


@memoize(4096)  #20 (line in Coconut source)
@_coconut_lazy_annotated  #21 (line in Coconut source)
def _found(cls: type, name: str) -> T.Any:  #21 (line in Coconut source)
    """What's called name in the instances declared for a type or the ones it's from, or None."""  #22 (line in Coconut source)
    return next((  #23 (line in Coconut source)
            _instances[base][name]  #25 (line in Coconut source)
            for base in cls.__mro__  #26 (line in Coconut source)
            if name in _instances.get(base, ())),  #27 (line in Coconut source)
        None)  #29 (line in Coconut source)



@_coconut_tco  #33 (line in Coconut source)
def _declared(x: T.Any, name: str) -> T.Any:  #33 (line in Coconut source)
    """
    The method called name in the instances declared for x's type (or, for a
    static method, for x itself if it's a type), or None if there isn't one.
    """  #37 (line in Coconut source)
    cls = x if (_coconut.isinstance)(x, type) else type(x)  #38 (line in Coconut source)
    found = _found(cls, name)  #39 (line in Coconut source)
    if found is None or cls is x and not (isinstance)(found, _STATIC):  #40 (line in Coconut source)
        return None  #41 (line in Coconut source)
    return _coconut_tail_call_of(found.__get__)(None if cls is x else x, cls)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared)  #33 (line in Coconut source)


def _has_class(x: T.Any) -> bool:  #45 (line in Coconut source)
    """Whether x is a class with type arguments, which doesn't always have the class's dunder methods."""  #46 (line in Coconut source)
    return (isinstance)(x, _ALIASES) and (_coconut.isinstance)(T.cast(T.Any, x).__origin__, type)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_class)  #45 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def declares(x: T.Any, name: str) -> bool:  #50 (line in Coconut source)
    """Whether an instance declared for x's type with @instance has a method called name."""  #51 (line in Coconut source)
    while True:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            return bool(_instances) and (  #52 (line in Coconut source)
                _declared(x, name) is not None  #53 (line in Coconut source)
                or _has_class(x) and declares(x.__origin__, name))  #54 (line in Coconut source)
        else:  #52 (line in Coconut source)
            _coconut_tail_operand_0 = bool(_instances)  #52 (line in Coconut source)
            if not _coconut_tail_operand_0:  #53 (line in Coconut source)
                return _coconut_tail_operand_0  #53 (line in Coconut source)
            if _declared(x, name) is not None:  #53 (line in Coconut source)
                return True  #53 (line in Coconut source)
            _coconut_tail_operand_0 = _has_class(x)  #54 (line in Coconut source)
            if not _coconut_tail_operand_0:  #54 (line in Coconut source)
                return _coconut_tail_operand_0  #54 (line in Coconut source)
            try:  #54 (line in Coconut source)
                _coconut_tre_check_0 = declares is _coconut_recursive_func_0  #54 (line in Coconut source)
            except _coconut.NameError:  #54 (line in Coconut source)
                _coconut_tre_check_0 = False  #54 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #54 (line in Coconut source)
                (x, name,) = (x.__origin__, name,)  #54 (line in Coconut source)
                continue  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                return _coconut_tail_call_of(declares)(x.__origin__, name)  #54 (line in Coconut source)
        return None  #50 (line in Coconut source)


_coconut_recursive_func_0 = declares  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(declares)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def defines(x: T.Any, name: str) -> bool:  #58 (line in Coconut source)
    """Whether x has the type class method called name, its own or from @instance."""  #59 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        return (hasattr(x, name)  #61 (line in Coconut source)
            or declares(x, name)  #62 (line in Coconut source)
            or _has_class(x) and hasattr(x.__origin__, name))  #63 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_tail_operand_1 = hasattr(x, name)  #61 (line in Coconut source)
        if _coconut_tail_operand_1:  #62 (line in Coconut source)
            return _coconut_tail_operand_1  #62 (line in Coconut source)
        _coconut_tail_operand_1 = declares(x, name)  #62 (line in Coconut source)
        if _coconut_tail_operand_1:  #63 (line in Coconut source)
            return _coconut_tail_operand_1  #63 (line in Coconut source)
        _coconut_tail_operand_1 = _has_class(x)  #63 (line in Coconut source)
        if not _coconut_tail_operand_1:  #63 (line in Coconut source)
            return _coconut_tail_operand_1  #63 (line in Coconut source)
        return _coconut_tail_call_of(hasattr)(x.__origin__, name)  #63 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(defines)  #58 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def method(x: T.Any, name: str) -> T.Any:  #67 (line in Coconut source)
    """x's type class method called name, its own or (if it has none) from @instance."""  #68 (line in Coconut source)
    while True:  #67 (line in Coconut source)
        if (__coconut_none_coalesce_0__ := getattr(x, name, None)) is None:  #70 (line in Coconut source)
            if (__coconut_none_coalesce_1__ := _declared(x, name)) is None:  #71 (line in Coconut source)
                if _has_class(x):  #72 (line in Coconut source)
                    try:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = method is _coconut_recursive_func_1  #72 (line in Coconut source)
                    except _coconut.NameError:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = False  #72 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #72 (line in Coconut source)
                        (x, name,) = (x.__origin__, name,)  #72 (line in Coconut source)
                        continue  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        return _coconut_tail_call_of(method)(x.__origin__, name)  #72 (line in Coconut source)
                return None  #69 (line in Coconut source)
            return __coconut_none_coalesce_1__  #71 (line in Coconut source)
        return __coconut_none_coalesce_0__  #70 (line in Coconut source)
        return None  #67 (line in Coconut source)


_coconut_recursive_func_1 = method  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(method)  #67 (line in Coconut source)


def noInstance(cls_name: str, x: T.Any) -> T.NoReturn:  #76 (line in Coconut source)
    """
    noInstance(cls_name, x) raises the TypeError for a value (or a type) x
    with no instance of the type class cls_name.
    """  #80 (line in Coconut source)
    raise TypeError(  #81 (line in Coconut source)
        "no " + cls_name + " instance for " + repr(x if (_coconut.isinstance)(x, type) else type(x)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noInstance)  #76 (line in Coconut source)


def _declare(cls: type, methods: T.Dict[str, T.Any]) -> None:  #86 (line in Coconut source)
    _instances.update({cls: {**_instances.get(cls, {}), **methods}})  # NOQA (declaring an instance is the point)  #87 (line in Coconut source)
    _found.cache_clear()  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declare)  #86 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #91 (line in Coconut source)

def instance(*types: T.Any) -> _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]:  #91 (line in Coconut source)
    """
    instance declares type class instances for types that are defined
    elsewhere, where the methods can't go in the type itself:
        @instance(deque)
        class DequeMonoid(deque):
            @staticmethod
            def __mempty__() = deque()

            def __mappend__(self, other) = self + other
    is equivalent to the Haskell
        instance Monoid (Deque a) where
            mempty = Deque.empty
            mappend = (+)
    The class only holds the methods and is never instantiated; making it a
    subclass of the type it's for, where Python allows that, just tells type
    checkers what self is. An instance also applies to subclasses of its
    types, and a type's own methods take precedence over it.
    """  #109 (line in Coconut source)
    unwanted = [tp for tp in types if not (_coconut.isinstance)(tp, type)]  #110 (line in Coconut source)
    if not types or unwanted:  #111 (line in Coconut source)
        raise TypeError(  #112 (line in Coconut source)
            "instance takes the types to declare instances for"  #113 (line in Coconut source)
            + "".join([f", not {tp!r}" for tp in unwanted]))  #114 (line in Coconut source)

    def declare(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #117 (line in Coconut source)
        methods = {  #118 (line in Coconut source)
            name: val  #119 (line in Coconut source)
            for name, val in vars(cls).items()  #120 (line in Coconut source)
            if name.startswith("__") and (callable(val) or (isinstance)(val, _STATIC))}  #121 (line in Coconut source)
        (  #123 (line in Coconut source)
            (consume)(  #126 (line in Coconut source)
            (map)(_coconut_complex_partial(_declare, {1: methods}, 2, ()), types)))  #125 (line in Coconut source)
        return cls  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(declare, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #117 (line in Coconut source)


    return declare  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instance)  #91 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #133 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #133 (line in Coconut source)

def overloaded(default: _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_R_0]) -> _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_R_0]:  #133 (line in Coconut source)
    """
    overloaded turns a function into a type class method, dispatched on its
    first argument, whose own body is the default implementation:
        @overloaded
        def describe(x: T.Any) -> str = "a " + type(x).__name__
    is equivalent to the Haskell
        class Describe a where
            describe :: a -> String
            describe x = "a " ++ ...
    A type implements describe with a method called __describe__, either its
    own or in an @instance. For a method with no default, make the body
    noInstance("Describe", x). If the first argument is a type, a static
    method implements it, which gives return-type polymorphism, as in
    minBound(Bool).
    """  #148 (line in Coconut source)
    name = f"__{default.__name__}__"  #149 (line in Coconut source)

    @_functools.wraps(default)  #151 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut_typevar_P_0": lambda: not TYPE_CHECKING and _coconut_typevar_P_0, "_coconut_typevar_R_0": lambda: not TYPE_CHECKING and _coconut_typevar_R_0})  #152 (line in Coconut source)
    def dispatch(*args: _coconut_typevar_P_0.args, **kwargs: _coconut_typevar_P_0.kwargs) -> _coconut_typevar_R_0:  #152 (line in Coconut source)
        if args and (defines)(args[0], name):  #153 (line in Coconut source)
            return _coconut_tail_call_of(method(args[0], name))(*args[1:], **kwargs)  #154 (line in Coconut source)
        return _coconut_tail_call_of(default)(*args, **kwargs)  #155 (line in Coconut source)


    return dispatch  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overloaded)  #133 (line in Coconut source)


__all__ = ["declares", "defines", "method", "noInstance", "instance", "overloaded"]  #160 (line in Coconut source)
