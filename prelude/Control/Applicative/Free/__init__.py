#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe6d51c43

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Applicative/Free/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative.Free (the free package): free applicatives, for
programs whose instructions don't depend on each other's results, so that
they can be inspected (runAp_, effects) before they're run, or run at once.

    data Field(name, parse)

    config = Config `fmap` liftAp(Field("host", str)) `ap` liftAp(Field("port", int))

    runAp_(f => [f.name], config) == ["host", "port"]
    runAp(f => lookupEnv(f.name) |> fmap$(m => f.parse(m.x)), config)  # in IO
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import mconcat  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.foldable import sequenceA  #17 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)


class _coconut_union__Code(_coconut.union_base):  #21 (line in Coconut source)
    """
    A free applicative, as a tree of applications. It's run by flattening
    it into its instructions in postfix order, so it can be any depth.
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Push], _coconut.typing.Type[_Effect], _coconut.typing.Type[_Apply], _coconut.typing.Type[_Program], _coconut.typing.Type[_Call]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Code]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('_Push', '_Effect', '_Apply', '_Program', '_Call')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Code = _coconut.class_named(_coconut_py_str('_Code'))(_coconut_union__Code)  #21 (line in Coconut source)
class _Push(_coconut_union__Code, _coconut.NamedTuple("_Push", [("x", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('x',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        x: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #26 (line in Coconut source)
class _Effect(_coconut_union__Code, _coconut.NamedTuple("_Effect", [("fx", 'T.Any')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('fx',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        fx: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #27 (line in Coconut source)
class _Apply(_coconut_union__Code, _coconut.NamedTuple("_Apply", [("func", '_Code'), ("arg", '_Code')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        func: _Code  #28 (line in Coconut source)
        arg: _Code  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #28 (line in Coconut source)
class _Program(_coconut_union__Code, _coconut.NamedTuple("_Program", [("code", '_coconut.typing.Sequence[T.Any]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('code',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        code: _coconut.typing.Sequence[T.Any]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #29 (line in Coconut source)
class _Call(_coconut_union__Code, _coconut.collections.namedtuple("_Call", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #21 (line in Coconut source)
    _Code: _coconut.typing.TypeAlias = _Push | _Effect | _Apply | _Program | _Call  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union__Code.__union_variants__ = (_Push, _Effect, _Apply, _Program, _Call)  #21 (line in Coconut source)
    _coconut_union__Code.__union__ = _coconut_union__Code  #21 (line in Coconut source)
    _Code = _coconut_union__Code  #21 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #33 (line in Coconut source)



if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _next_instruction(codes: _Stack) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Stack])]:  #36 (line in Coconut source)
        """The first instruction of a stack of codes, and the codes left."""  #36 (line in Coconut source)

        if not codes:  #39 (line in Coconut source)
            return None  #39 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((codes,)))  #40 (line in Coconut source)
        if _coconut.isinstance(codes, _coconut.abc.Sequence) and not _coconut.isinstance(codes, (_coconut.str, _coconut.bytes)) and _coconut.len(codes) == 2 and _coconut.bool():  #40 (line in Coconut source)
            func = arg = _coconut_case_rest_0 = _coconut_sentinel  #40 (line in Coconut source)
            _coconut_case_item_0 = codes[0]  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Apply)  #40 (line in Coconut source)
            return _next_instruction((func, (arg, (_Call(), _coconut_case_rest_0))))  #40 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((codes,)))  #41 (line in Coconut source)
        if _coconut.isinstance(codes, _coconut.abc.Sequence) and not _coconut.isinstance(codes, (_coconut.str, _coconut.bytes)) and _coconut.len(codes) == 2 and _coconut.bool():  #42 (line in Coconut source)
            code = _coconut_case_rest_1 = _coconut_sentinel  #41 (line in Coconut source)
            _coconut_case_item_1 = codes[0]  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Program)  #41 (line in Coconut source)
            return _next_instruction(  #41 (line in Coconut source)
                reduce(lambda codes, c: (c, codes), reversed(code), _coconut_case_rest_1))  #42 (line in Coconut source)
        _coconut_case_codes_0 = _coconut_sentinel  #44 (line in Coconut source)
        return (_coconut_case_codes_0[0], _coconut_case_codes_0[1])  #44 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 codes', {"codes": '_Stack', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Stack])]'})  #36 (line in Coconut source)
    def _next_instruction(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """The first instruction of a stack of codes, and the codes left."""  #36 (line in Coconut source)
        while True:  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("codes" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("codes")  #39 (line in Coconut source)
                    _coconut_match_set_name_codes = _coconut_match_temp_0  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    codes = _coconut_match_set_name_codes  #39 (line in Coconut source)
                    if not codes:  #39 (line in Coconut source)

                        return None  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        _coconut_match_check_0 = False  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if not TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #40 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #40 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #40 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #40 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #40 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, _Apply):  #40 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Apply and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Apply, '_Apply', 2)  #40 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #40 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_3[0]  #40 (line in Coconut source)
                                    _coconut_match_set_name_arg = _coconut_match_temp_3[1]  #40 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                    if _coconut_match_check_0:  #40 (line in Coconut source)
                        func = _coconut_match_set_name_func  #40 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #40 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #40 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #40 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Apply(func, arg), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                        try:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = _next_instruction is _coconut_recursive_func_0  #40 (line in Coconut source)
                        except _coconut.NameError:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = False  #40 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #40 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = ((func, (arg, (_Call(), rest))),), {}  #40 (line in Coconut source)
                            continue  #40 (line in Coconut source)
                        else:  #40 (line in Coconut source)
                            return _coconut_tail_call_of(_next_instruction)((func, (arg, (_Call(), rest))))  #40 (line in Coconut source)


            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #41 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #41 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #41 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_5, _Program):  #41 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Program and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, _Program, '_Program', 1)  #41 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #41 (line in Coconut source)
                                    _coconut_match_set_name_code = _coconut_match_temp_6[0]  #41 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                        _coconut_match_check_0 = True  #41 (line in Coconut source)
                    if _coconut_match_check_0:  #41 (line in Coconut source)
                        code = _coconut_match_set_name_code  #41 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #41 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #41 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Program(code), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                        return _coconut_tail_call_of(_next_instruction)(  #41 (line in Coconut source)
                            reduce(lambda codes, c: (c, codes), reversed(code), rest))  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("codes" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("codes")  #44 (line in Coconut source)
                    _coconut_match_set_name_codes = _coconut_match_temp_7  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    codes = _coconut_match_set_name_codes  #44 (line in Coconut source)

                    return (codes[0], codes[1])  #44 (line in Coconut source)



            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _next_instruction', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)
            return None  #36 (line in Coconut source)

    _coconut_recursive_func_0 = _next_instruction  #36 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.Tuple['_Code'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('code',)  #47 (line in Coconut source)
        def __new__(cls, code: '_Code') -> 'Ap[_coconut.typing.Any]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def code(self) -> '_Code':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.NamedTuple("Ap", [("code", '_Code')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Ap(_coconut_data_fields_Ap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
    """
    data Ap f a
    -- build one from liftAp, pure, fmap, and ap (or traverse, ...)
    """  #51 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('code',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        code: _Code  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Ap[_coconut_typevar_B_0]:  #53 (line in Coconut source)
        return Ap(_Push(x))  #53 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Ap[_coconut_typevar_B_1]:  #55 (line in Coconut source)
        return Ap(_Apply(_Push(func), self.code))  #55 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Ap[T.Any]:  #57 (line in Coconut source)
        return Ap(  #57 (line in Coconut source)
            _Apply(self.code, ((asTypeOf)(other, self)).code))  #58 (line in Coconut source)


    def __repr__(self) -> str:  #61 (line in Coconut source)
        return f"<Ap of {effects(self)!r}>"  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #61 (line in Coconut source)

_nullAp: Ap[T.Any] = Ap(_Push(()))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


def _program(m: T.Any) -> T.Tuple[T.Any, ...]:  #67 (line in Coconut source)
    return ((tuple)(unfold(_next_instruction, (((asTypeOf)(m, _nullAp)).code, ()))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #67 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _execute(state: (_coconut.typing.Tuple[_Stack, _Stack]), instruction: T.Any) -> (_coconut.typing.Tuple[_Stack, _Stack]):  #72 (line in Coconut source)
        """Runs an instruction on (the stack of values, the effects' results that are left)."""  #72 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #75 (line in Coconut source)
        _coconut_case_item_2 = state  #75 (line in Coconut source)
        _coconut_case_item_3 = instruction  #75 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #75 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _Push)  #75 (line in Coconut source)
            _coconut_case_stack_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
            _coconut_case_results_0 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_3.x  #75 (line in Coconut source)
            return ((_coconut_case_x_0, _coconut_case_stack_0), _coconut_case_results_0)  #75 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #76 (line in Coconut source)
        _coconut_case_item_4 = state  #76 (line in Coconut source)
        _coconut_case_item_5 = instruction  #76 (line in Coconut source)
        if _coconut.bool():  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #76 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #76 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #76 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Effect)  #76 (line in Coconut source)
            _coconut_case_stack_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            y = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            _coconut_case_results_1 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            return ((y, _coconut_case_stack_1), _coconut_case_results_1)  #76 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #77 (line in Coconut source)
        _coconut_case_item_7 = state  #77 (line in Coconut source)
        _coconut_case_item_8 = instruction  #77 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #77 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #77 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #77 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #77 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #77 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _Call)  #77 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            func = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            _coconut_case_stack_2 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            _coconut_case_results_2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            return ((func(_coconut_case_x_1), _coconut_case_stack_2), _coconut_case_results_2)  #77 (line in Coconut source)
        _coconut_case_instruction_0 = _coconut_sentinel  #78 (line in Coconut source)
        return error(f"bad free applicative instruction: {_coconut_case_instruction_0}")  #78 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 state, instruction', {"state": '(_coconut.typing.Tuple[_Stack, _Stack])', "instruction": 'T.Any', "return": '(_coconut.typing.Tuple[_Stack, _Stack])'})  #72 (line in Coconut source)
    def _execute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """Runs an instruction on (the stack of values, the effects' results that are left)."""  #72 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if not TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #75 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #75 (line in Coconut source)
                if _coconut_match_args_len == 2:  #75 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #75 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2) and (_coconut.isinstance(_coconut_match_temp_9, _Push)):  #75 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_8[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_8[1]  #75 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Push and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, _Push, '_Push', 1)  #75 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_1 = True  #75 (line in Coconut source)
                if _coconut_match_check_1:  #75 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #75 (line in Coconut source)
                    results = _coconut_match_set_name_results  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #75 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((stack, results), _Push(x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)

                    return ((x, stack), results)  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #76 (line in Coconut source)
                if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #76 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut.isinstance(_coconut_match_temp_12, _Effect)):  #76 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_11[0]  #76 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[1]  #76 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Effect and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, _Effect, '_Effect', 1)  #76 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2) and (_coconut_match_temp_14 is not None):  #76 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_13[0]  #76 (line in Coconut source)
                            _coconut_match_set_name_results = _coconut_match_temp_13[1]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_1 = True  #76 (line in Coconut source)
                if _coconut_match_check_1:  #76 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #76 (line in Coconut source)
                    y = _coconut_match_set_name_y  #76 (line in Coconut source)
                    results = _coconut_match_set_name_results  #76 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #76 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((stack, (y, results)), _Effect(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

                    return ((y, stack), results)  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #77 (line in Coconut source)
                if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #77 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut.isinstance(_coconut_match_temp_16, _Call)):  #77 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_15[1]  #77 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Call and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, _Call, '_Call', 0)  #77 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2) and (_coconut_match_temp_18 is not None):  #77 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #77 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_17[1]  #77 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #77 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_19[0]  #77 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_19[1]  #77 (line in Coconut source)
                                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                    _coconut_match_check_1 = True  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)
                    func = _coconut_match_set_name_func  #77 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #77 (line in Coconut source)
                    results = _coconut_match_set_name_results  #77 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #77 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((x, (func, stack)), results), _Call())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)

                    return ((func(x), stack), results)  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("instruction" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #78 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("instruction")  #78 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_20  #78 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_match_temp_21  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                state = _coconut_match_set_name_state  #78 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #78 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"bad free applicative instruction: {instruction}")  #78 (line in Coconut source)



        if _coconut_match_check_1 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _execute', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




def _finish(program: T.Tuple[T.Any, ...], results: _coconut.typing.Sequence[T.Any]) -> T.Any:  #81 (line in Coconut source)
    return reduce(  #82 (line in Coconut source)
        _execute, program, ((), reduce(lambda rest, y: (y, rest), reversed(results), ()))  #83 (line in Coconut source)
        )[0][0]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #81 (line in Coconut source)


def liftAp(fx: T.Any) -> Ap[T.Any]:  #87 (line in Coconut source)
    """
    liftAp :: f a -> Ap f a
    -- the program of the one instruction fx
    """  #91 (line in Coconut source)
    return Ap(_Effect(fx))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAp)  #87 (line in Coconut source)


def effects(m: T.Any) -> T.List[T.Any]:  #95 (line in Coconut source)
    """
    effects :: Ap f a -> [f _]
    -- m's instructions, in order (runAp_(fx => [fx], m) in Haskell)
    """  #99 (line in Coconut source)
    return [c.fx for c in _program(m) if (_coconut.isinstance)(c, _Effect)]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effects)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def runAp(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    runAp :: Applicative g => (forall x. f x -> g x) -> Ap f a -> g a
    -- interprets each instruction with nat, an applicative action of g
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_finish, _program(m)), sequenceA([nat(fx) for fx in effects(m)]))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAp)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def runAp_(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    runAp_ :: Monoid m => (forall a. f a -> m) -> Ap f b -> m
    -- combines what func says about each instruction, without running it
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)((map)(func, effects(m)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAp_)  #111 (line in Coconut source)


def hoistAp(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> Ap[T.Any]:  #119 (line in Coconut source)
    """
    hoistAp :: (forall a. f a -> g a) -> Ap f b -> Ap g b
    -- translates every instruction with nat
    """  #123 (line in Coconut source)
    return Ap(  #124 (line in Coconut source)
        _Program(  #125 (line in Coconut source)
            tuple(  #126 (line in Coconut source)
                (_Effect(nat(c.fx)) if (_coconut.isinstance)(c, _Effect) else c for c in _program(m)))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistAp)  #119 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def retractAp(m: T.Any) -> T.Any:  #133 (line in Coconut source)
    """
    retractAp :: Applicative f => Ap f a -> f a
    -- runs a program whose instructions are themselves actions
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(runAp)(ident, m)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractAp)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def iterAp(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #141 (line in Coconut source)
    """
    iterAp :: Functor g => (g a -> a) -> Ap g a -> a
    -- alg gets each instruction, holding the final results that its own
    --  results lead to
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(_iter_ap)(alg, _program(m), tuple(effects(m)), ())  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterAp)  #141 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _iter_ap(alg: _coconut.typing.Callable[[T.Any], T.Any], program: T.Tuple[T.Any, ...], fxs: T.Tuple[T.Any, ...], done: T.Tuple[T.Any, ...]) -> T.Any:  #150 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((fxs,)))  #157 (line in Coconut source)
        if _coconut.isinstance(fxs, _coconut.abc.Sequence) and _coconut.len(fxs) == 0:  #157 (line in Coconut source)
            return _finish(program, done)  #157 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fxs,)))  #158 (line in Coconut source)
        _coconut_case_item_11 = fxs  #158 (line in Coconut source)
        if _coconut.bool():  #158 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #158 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) >= 1  #158 (line in Coconut source)
            fx = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_11)[1:]  #158 (line in Coconut source)
            return alg(  #158 (line in Coconut source)
                fmap(lambda y: _iter_ap(alg, program, tuple(rest), done + (y,)), fx))  #159 (line in Coconut source)


        raise _coconut.NotImplementedError  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('3 alg, program, fxs, done', {"alg": '_coconut.typing.Callable[[T.Any], T.Any]', "program": 'T.Tuple[T.Any, ...]', "fxs": 'T.Tuple[T.Any, ...]', "done": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #150 (line in Coconut source)
    def _iter_ap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #150 (line in Coconut source)
        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_args[1]  #157 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2]  #157 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #157 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 0):  #157 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_23  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #157 (line in Coconut source)
                program = _coconut_match_set_name_program  #157 (line in Coconut source)
                done = _coconut_match_set_name_done  #157 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #157 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(alg, program, (), done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)

                return _coconut_tail_call_of(_finish)(program, done)  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[2]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)):  #158 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_program = _coconut_match_args[1]  #158 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut.list(_coconut_match_args[2]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[2]) is not _coconut.list else _coconut_match_args[2]  #158 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #158 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_24) >= 1:  #158 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_24[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_25  #158 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24[1:]  #158 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_26  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #158 (line in Coconut source)
                program = _coconut_match_set_name_program  #158 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #158 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #158 (line in Coconut source)
                done = _coconut_match_set_name_done  #158 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types))):  #158 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(alg, program, (fx, *rest), done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)

                return _coconut_tail_call_of(alg)(  #158 (line in Coconut source)
                    fmap(lambda y: _iter_ap(alg, program, tuple(rest), done + (y,)), fx))  #159 (line in Coconut source)



        if _coconut_match_check_2 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _iter_ap', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)




__all__ = [  #163 (line in Coconut source)
    "Ap",  #164 (line in Coconut source)
    "liftAp",  #165 (line in Coconut source)
    "effects",  #166 (line in Coconut source)
    "runAp",  #167 (line in Coconut source)
    "runAp_",  #168 (line in Coconut source)
    "hoistAp",  #169 (line in Coconut source)
    "retractAp",  #170 (line in Coconut source)
    "iterAp"]  #171 (line in Coconut source)
