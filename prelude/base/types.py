#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4792a05

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's basic data types (Bool, Maybe, Either, Ordering, tuples),
the Eq and Ord type classes, and basic combinators.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
import builtins as _builtins  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import Polymorphic  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.deriving import Bounded  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #17 (line in Coconut source)
from prelude.base.deriving import Enum  #17 (line in Coconut source)
from prelude.base.deriving import Eq  #17 (line in Coconut source)
from prelude.base.deriving import Ord  #17 (line in Coconut source)
from prelude.base.deriving import Read  #17 (line in Coconut source)
from prelude.util import or_builtin  #18 (line in Coconut source)


#: Haskell's (), whose only value is ()
if TYPE_CHECKING:  #22 (line in Coconut source)
    Unit = _coconut.TypeAliasType("Unit", '(_coconut.typing.Tuple[()])')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Unit = _coconut_type_alias('Unit', '(_coconut.typing.Tuple[()])', _coconut.globals())  #22 (line in Coconut source)



# Bool:

Bool = bool  #27 (line in Coconut source)


def not_(x: bool) -> bool:  #30 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #34 (line in Coconut source)
    return not x  #35 (line in Coconut source)


#: otherwise :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #30 (line in Coconut source)


otherwise: bool = True  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


# Ordering:


@deriving(Ord, Enum, Bounded, Read)  #45 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Ordering'))  #46 (line in Coconut source)
class _coconut_union_Ordering(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #51 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LT], _coconut.typing.Type[EQ], _coconut.typing.Type[GT]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ordering]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('LT', 'EQ', 'GT')  #46 (line in Coconut source)

    @staticmethod  #62 (line in Coconut source)
    def __mempty__() -> Ordering:  #63 (line in Coconut source)
        return EQ()  #63 (line in Coconut source)


    if TYPE_CHECKING:  #65 (line in Coconut source)
        def __mappend__(self: Ordering, other: Ordering) -> Ordering:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #65 (line in Coconut source)
                if _coconut.isinstance(self, EQ) or _coconut.isinstance(self, LT) or _coconut.isinstance(self, GT):  #65 (line in Coconut source)
                    pass  #65 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #65 (line in Coconut source)
            if _coconut.isinstance(self, EQ):  #67 (line in Coconut source)
                return other  #67 (line in Coconut source)
            if (_coconut.isinstance(self, LT) or _coconut.isinstance(self, GT)):  #68 (line in Coconut source)
                o = self  #68 (line in Coconut source)
                return o  #68 (line in Coconut source)


            raise _coconut.NotImplementedError  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Ordering', "return": 'Ordering'}, classdict=_coconut.locals())  #65 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #65 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #65 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, EQ):  #67 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, EQ, 'EQ', 0)  #67 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #67 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    other = _coconut_match_set_name_other  #67 (line in Coconut source)

                    return other  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("o" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_args[0]  #68 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    _coconut_match_check_0 = False  #68 (line in Coconut source)
                    if not _coconut_match_check_0:  #68 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, LT):  #68 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, LT, 'LT', 0)  #68 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)

                    if not _coconut_match_check_0:  #68 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3  #68 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, GT):  #68 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, GT, 'GT', 0)  #68 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)

                if _coconut_match_check_0:  #68 (line in Coconut source)
                    o = _coconut_match_set_name_o  #68 (line in Coconut source)

                    return o  #68 (line in Coconut source)



            if _coconut_match_check_0 is False:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
class LT(_coconut_union_Ordering, _coconut.collections.namedtuple("LT", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def __bool__(self) -> bool:  #54 (line in Coconut source)
        return True  #54 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

class EQ(_coconut_union_Ordering, _coconut.collections.namedtuple("EQ", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)


class GT(_coconut_union_Ordering, _coconut.collections.namedtuple("GT", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    def __bool__(self) -> bool:  #59 (line in Coconut source)
        return True  #59 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    Ordering: _coconut.typing.TypeAlias = LT | EQ | GT  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Ordering.__union_variants__ = (LT, EQ, GT)  #46 (line in Coconut source)
    _coconut_union_Ordering.__union__ = _coconut_union_Ordering  #46 (line in Coconut source)
    Ordering = _coconut_union_Ordering  #46 (line in Coconut source)

lt: Ordering = LT()  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
eq: Ordering = EQ()  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
gt: Ordering = GT()  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #76 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #76 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #76 (line in Coconut source)

        if x == y:  #81 (line in Coconut source)
            return eq  #81 (line in Coconut source)
        if x < y:  #82 (line in Coconut source)
            return lt  #82 (line in Coconut source)
        return gt  #83 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"return": 'Ordering'})  #76 (line in Coconut source)
    def compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #81 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                y = _coconut_match_set_name_y  #81 (line in Coconut source)
                if x == y:  #81 (line in Coconut source)

                    return eq  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_1 = False  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #82 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)
                if x < y:  #82 (line in Coconut source)

                    return lt  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_1 = False  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)

                return gt  #83 (line in Coconut source)



        if _coconut_match_check_1 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #87 (line in Coconut source)

@or_builtin(_builtins.max)  #86 (line in Coconut source)
@_coconut_lazy_annotated  #87 (line in Coconut source)
def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #87 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- given anything but two arguments, this is Python's max (see maximum
    --  for the maximum of a Foldable)
    """  #92 (line in Coconut source)
    return y if x <= y else x  #93 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #97 (line in Coconut source)

@or_builtin(_builtins.min)  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #97 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- given anything but two arguments, this is Python's min (see minimum
    --  for the minimum of a Foldable)
    """  #102 (line in Coconut source)
    return x if x <= y else y  #103 (line in Coconut source)


# Maybe:



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #137 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Maybe: 'Maybe[_coconut.typing.Any]'  #110 (line in Coconut source)
@deriving(Ord, Read)  #109 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Maybe'))  #110 (line in Coconut source)
class _coconut_union_Maybe(_coconut.union_base, Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #110 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #115 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]], ...]]'  #110 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]]]'  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        _coconut_union_variants = ('Nothing', 'Just')  #110 (line in Coconut source)

    @staticmethod  #120 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #121 (line in Coconut source)
        return Just(x)  #121 (line in Coconut source)


    @staticmethod  #123 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #124 (line in Coconut source)
        return Nothing()  #124 (line in Coconut source)


    @staticmethod  #126 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #127 (line in Coconut source)
        return Nothing()  #127 (line in Coconut source)


    @staticmethod  #129 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #130 (line in Coconut source)
        return Nothing()  #130 (line in Coconut source)


    if TYPE_CHECKING:  #132 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #132 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #132 (line in Coconut source)
                    pass  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #132 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #134 (line in Coconut source)
                x = self.x  #134 (line in Coconut source)
                return Just(func(x))  #134 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #135 (line in Coconut source)
                return Nothing()  #135 (line in Coconut source)

            raise _coconut.NotImplementedError  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #132 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #132 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #132 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #132 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
            if not _coconut_match_check_2:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #134 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, Just, 'Just', 1)  #134 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_12  #134 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #134 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_2 = True  #134 (line in Coconut source)
                if _coconut_match_check_2:  #134 (line in Coconut source)
                    x = _coconut_match_set_name_x  #134 (line in Coconut source)
                    func = _coconut_match_set_name_func  #134 (line in Coconut source)

                    return Just(func(x))  #134 (line in Coconut source)

            if not _coconut_match_check_2:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Nothing):  #135 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  #135 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_2 = True  #135 (line in Coconut source)
                if _coconut_match_check_2:  #135 (line in Coconut source)

                    return Nothing()  #135 (line in Coconut source)


            if _coconut_match_check_2 is False:  #132 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




    if TYPE_CHECKING:  #137 (line in Coconut source)
        @_coconut_tco  #137 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #137 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #137 (line in Coconut source)
                    pass  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #137 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #139 (line in Coconut source)
                x = self.x  #139 (line in Coconut source)
                return func(x)  #139 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #140 (line in Coconut source)
                return Nothing()  #140 (line in Coconut source)

            raise _coconut.NotImplementedError  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        @_coconut_tco  #137 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #137 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #137 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #137 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
            if not _coconut_match_check_3:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Just):  #139 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Just, 'Just', 1)  #139 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #139 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_3 = True  #139 (line in Coconut source)
                if _coconut_match_check_3:  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)
                    func = _coconut_match_set_name_func  #139 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #139 (line in Coconut source)

            if not _coconut_match_check_3:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Nothing):  #140 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  #140 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_3 = True  #140 (line in Coconut source)
                if _coconut_match_check_3:  #140 (line in Coconut source)

                    return Nothing()  #140 (line in Coconut source)


            if _coconut_match_check_3 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




    if TYPE_CHECKING:  #142 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #142 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #142 (line in Coconut source)
                    pass  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #142 (line in Coconut source)
            _coconut_case_item_0 = other  #144 (line in Coconut source)
            if _coconut.isinstance(self, Just) and _coconut.bool():  #144 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Just)  #144 (line in Coconut source)
                x = self.x  #144 (line in Coconut source)
                y = _coconut_case_item_0.x  #144 (line in Coconut source)
                return Just(mappend(x, y))  #144 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #145 (line in Coconut source)
                m = self  #145 (line in Coconut source)
                return m  #145 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #146 (line in Coconut source)
                return other  #146 (line in Coconut source)

            raise _coconut.NotImplementedError  #142 (line in Coconut source)
    else:  #142 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #142 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #142 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #142 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #142 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
            if not _coconut_match_check_4:  #144 (line in Coconut source)
                if not TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just)) if _coconut_match_args_len == 2 else False  #144 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #144 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #144 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[0]  #144 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[1]  #144 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Just))) and (_coconut.isinstance(_coconut_match_temp_22, Just)):  #144 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Just, 'Just', 1)  #144 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Just, 'Just', 1)  #144 (line in Coconut source)
                            if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #144 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_23[0]  #144 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_24[0]  #144 (line in Coconut source)
                                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                    _coconut_match_check_4 = True  #144 (line in Coconut source)
                    if _coconut_match_check_4:  #144 (line in Coconut source)
                        x = _coconut_match_set_name_x  #144 (line in Coconut source)
                        y = _coconut_match_set_name_y  #144 (line in Coconut source)

                        return Just(mappend(x, y))  #144 (line in Coconut source)

            if not _coconut_match_check_4:  #145 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #145 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #145 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #145 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, Just)):  #145 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, Just, 'Just', 1)  #145 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #145 (line in Coconut source)
                                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                    _coconut_match_check_4 = True  #145 (line in Coconut source)
                    if _coconut_match_check_4:  #145 (line in Coconut source)
                        m = _coconut_match_set_name_m  #145 (line in Coconut source)

                        return m  #145 (line in Coconut source)

            if not _coconut_match_check_4:  #146 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #146 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #146 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #146 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  #146 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_28  #146 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_4 = True  #146 (line in Coconut source)
                if _coconut_match_check_4:  #146 (line in Coconut source)
                    other = _coconut_match_set_name_other  #146 (line in Coconut source)

                    return other  #146 (line in Coconut source)


            if _coconut_match_check_4 is False:  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




    if TYPE_CHECKING:  #148 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]) -> _coconut.typing.Sequence[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #148 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #148 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #150 (line in Coconut source)
                x = self.x  #150 (line in Coconut source)
                return [x,]  #150 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #151 (line in Coconut source)
                return []  #151 (line in Coconut source)

            raise _coconut.NotImplementedError  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #148 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #148 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #148 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #148 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
            if not _coconut_match_check_5:  #150 (line in Coconut source)
                if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Just):  #150 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Just, 'Just', 1)  #150 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #150 (line in Coconut source)
                            if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                _coconut_match_check_5 = True  #150 (line in Coconut source)
                if _coconut_match_check_5:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    return [x,]  #150 (line in Coconut source)

            if not _coconut_match_check_5:  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Nothing):  #151 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  #151 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_5 = True  #151 (line in Coconut source)
                if _coconut_match_check_5:  #151 (line in Coconut source)

                    return []  #151 (line in Coconut source)


            if _coconut_match_check_5 is False:  #148 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




    if TYPE_CHECKING:  #153 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #153 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #153 (line in Coconut source)
                    pass  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #153 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #155 (line in Coconut source)
                m = self  #155 (line in Coconut source)
                return m  #155 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #156 (line in Coconut source)
                return other  #156 (line in Coconut source)

            raise _coconut.NotImplementedError  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #153 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #153 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #153 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            if not _coconut_match_check_6:  #155 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, Just):  #155 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, Just, 'Just', 1)  #155 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_6 = True  #155 (line in Coconut source)
                if _coconut_match_check_6:  #155 (line in Coconut source)
                    m = _coconut_match_set_name_m  #155 (line in Coconut source)

                    return m  #155 (line in Coconut source)

            if not _coconut_match_check_6:  #156 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #156 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Nothing):  #156 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  #156 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_37  #156 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_6 = True  #156 (line in Coconut source)
                if _coconut_match_check_6:  #156 (line in Coconut source)
                    other = _coconut_match_set_name_other  #156 (line in Coconut source)

                    return other  #156 (line in Coconut source)


            if _coconut_match_check_6 is False:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




    if TYPE_CHECKING:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #158 (line in Coconut source)
                if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #158 (line in Coconut source)
                    pass  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #158 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #160 (line in Coconut source)
                x = self.x  #160 (line in Coconut source)
                return fmap(Just, func(x))  #160 (line in Coconut source)
            if _coconut.isinstance(self, Nothing):  #161 (line in Coconut source)
                m = self  #161 (line in Coconut source)
                return pure(m)  #161 (line in Coconut source)


            raise _coconut.NotImplementedError  #158 (line in Coconut source)
    else:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #158 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #158 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #158 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
            if not _coconut_match_check_7:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Just):  #160 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_39, Just, 'Just', 1)  #160 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_40  #160 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_7 = True  #160 (line in Coconut source)
                if _coconut_match_check_7:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)
                    func = _coconut_match_set_name_func  #160 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Just, func(x))  #160 (line in Coconut source)

            if not _coconut_match_check_7:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #161 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Nothing):  #161 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Nothing, 'Nothing', 0)  #161 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_7 = True  #161 (line in Coconut source)
                if _coconut_match_check_7:  #161 (line in Coconut source)
                    m = _coconut_match_set_name_m  #161 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(m)  #161 (line in Coconut source)



            if _coconut_match_check_7 is False:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #110 (line in Coconut source)
class Nothing(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut.collections.namedtuple("Nothing", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #116 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #116 (line in Coconut source)
        __iter_getitem__ = None  #116 (line in Coconut source)

if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #117 (line in Coconut source)
        __match_args__ = ('x',)  #117 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3'):  #117 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class Just(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut_data_fields_Just[_coconut_typevar_A_3], _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('x',)  #117 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        x: _coconut_typevar_A_3  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #117 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #117 (line in Coconut source)
        __iter_getitem__ = None  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #117 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    Maybe: _coconut.typing.TypeAlias = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _coconut_union_Maybe.__union_variants__ = (Nothing, Just)  #110 (line in Coconut source)
    _coconut_union_Maybe.__union__ = _coconut_union_Maybe  #110 (line in Coconut source)
    Maybe = _coconut_union_Maybe  #110 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #167 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #167 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #167 (line in Coconut source)

        if _coconut.isinstance(m, Nothing):  #172 (line in Coconut source)
            return default  #172 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #173 (line in Coconut source)
            x = m.x  #173 (line in Coconut source)
            return func(x)  #173 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #174 (line in Coconut source)
            _coconut_case_m_0 = m  #174 (line in Coconut source)
            return maybe(  #174 (line in Coconut source)
                default, func, (asTypeOf)(_coconut_case_m_0, nothing))  #175 (line in Coconut source)


        # Either:


        raise _coconut.NotImplementedError  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 default, func, m')  #167 (line in Coconut source)
    def maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #167 (line in Coconut source)
        while True:  #167 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #167 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
            if not _coconut_match_check_8:  #172 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_args[0]  #172 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, Nothing):  #172 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, Nothing, 'Nothing', 0)  #172 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_8 = True  #172 (line in Coconut source)
                if _coconut_match_check_8:  #172 (line in Coconut source)
                    default = _coconut_match_set_name_default  #172 (line in Coconut source)

                    return default  #172 (line in Coconut source)

            if not _coconut_match_check_8:  #173 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[1]  #173 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Just):  #173 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, Just, 'Just', 1)  #173 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #173 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_8 = True  #173 (line in Coconut source)
                if _coconut_match_check_8:  #173 (line in Coconut source)
                    func = _coconut_match_set_name_func  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  #173 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #173 (line in Coconut source)

            if not _coconut_match_check_8:  #174 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("default" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("default")  #174 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #174 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #174 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_48  #174 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #174 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_50, Polymorphic):  #174 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_50  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_8 = True  #174 (line in Coconut source)
                if _coconut_match_check_8:  #174 (line in Coconut source)
                    default = _coconut_match_set_name_default  #174 (line in Coconut source)
                    func = _coconut_match_set_name_func  #174 (line in Coconut source)
                    m = _coconut_match_set_name_m  #174 (line in Coconut source)

                    try:  #174 (line in Coconut source)
                        _coconut_tre_check_0 = maybe is _coconut_recursive_func_0  #174 (line in Coconut source)
                    except _coconut.NameError:  #174 (line in Coconut source)
                        _coconut_tre_check_0 = False  #174 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (default, func,  #174 (line in Coconut source)
                            (asTypeOf)(m, nothing),), {}  #175 (line in Coconut source)
                        continue  #174 (line in Coconut source)
                    else:  #174 (line in Coconut source)
                        return _coconut_tail_call_of(maybe)(default, func,  #174 (line in Coconut source)
                            (asTypeOf)(m, nothing))  #175 (line in Coconut source)







            if _coconut_match_check_8 is False:  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def maybe[A, B]', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            return None  #167 (line in Coconut source)

    _coconut_recursive_func_0 = maybe  #167 (line in Coconut source)



_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #208 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Either: 'Either[_coconut.typing.Any, _coconut.typing.Any]'  #183 (line in Coconut source)
@deriving(Ord, Read)  #182 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Either'))  #183 (line in Coconut source)
class _coconut_union_Either(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #183 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #187 (line in Coconut source)

    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('Left', 'Right')  #183 (line in Coconut source)

    @staticmethod  #197 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #198 (line in Coconut source)
        return Right(x)  #198 (line in Coconut source)


    @staticmethod  #200 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #201 (line in Coconut source)
        return Left(msg)  #201 (line in Coconut source)


    if TYPE_CHECKING:  #203 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #203 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #203 (line in Coconut source)
                if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #203 (line in Coconut source)
                    pass  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #203 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #205 (line in Coconut source)
                _coconut_case_x_0 = self.x  #205 (line in Coconut source)
                return Right(func(_coconut_case_x_0))  #205 (line in Coconut source)
            if _coconut.isinstance(self, Left):  #206 (line in Coconut source)
                _coconut_case_x_1 = self.x  #206 (line in Coconut source)
                return Left(_coconut_case_x_1)  #206 (line in Coconut source)

            raise _coconut.NotImplementedError  #203 (line in Coconut source)
    else:  #203 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #203 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #203 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #203 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #203 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
            if not _coconut_match_check_9:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #205 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #205 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Right):  #205 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, Right, 'Right', 1)  #205 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_52  #205 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #205 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #205 (line in Coconut source)
                            if not _coconut_match_kwargs:  #205 (line in Coconut source)
                                _coconut_match_check_9 = True  #205 (line in Coconut source)
                if _coconut_match_check_9:  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  #205 (line in Coconut source)
                    func = _coconut_match_set_name_func  #205 (line in Coconut source)

                    return Right(func(x))  #205 (line in Coconut source)

            if not _coconut_match_check_9:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
                if _coconut_match_args_len == 2:  #206 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Left):  #206 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, Left, 'Left', 1)  #206 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #206 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_9 = True  #206 (line in Coconut source)
                if _coconut_match_check_9:  #206 (line in Coconut source)
                    x = _coconut_match_set_name_x  #206 (line in Coconut source)

                    return Left(x)  #206 (line in Coconut source)


            if _coconut_match_check_9 is False:  #203 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




    if TYPE_CHECKING:  #208 (line in Coconut source)
        @_coconut_tco  #208 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_M_0, _coconut_typevar_B_4]]) -> Either[_coconut.Union[_coconut_typevar_L_0, _coconut_typevar_M_0], _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
            # (M, so that what can go wrong can be something else each time)
            def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #208 (line in Coconut source)
                if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #208 (line in Coconut source)
                    pass  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #208 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #211 (line in Coconut source)
                _coconut_case_x_2 = self.x  #211 (line in Coconut source)
                return func(_coconut_case_x_2)  #211 (line in Coconut source)
            if _coconut.isinstance(self, Left):  #212 (line in Coconut source)
                _coconut_case_x_3 = self.x  #212 (line in Coconut source)
                return Left(_coconut_case_x_3)  #212 (line in Coconut source)

            raise _coconut.NotImplementedError  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        @_coconut_tco  #208 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #208 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #208 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #208 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #208 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
            if not _coconut_match_check_10:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #211 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #211 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Right):  #211 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_56, Right, 'Right', 1)  #211 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_57  #211 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #211 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_58[0]  #211 (line in Coconut source)
                            if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                _coconut_match_check_10 = True  #211 (line in Coconut source)
                if _coconut_match_check_10:  #211 (line in Coconut source)
                    x = _coconut_match_set_name_x  #211 (line in Coconut source)
                    func = _coconut_match_set_name_func  #211 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #211 (line in Coconut source)

            if not _coconut_match_check_10:  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
                if _coconut_match_args_len == 2:  #212 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Left):  #212 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_data_fields(_coconut_match_temp_59, Left, 'Left', 1)  #212 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #212 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_60[0]  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_10 = True  #212 (line in Coconut source)
                if _coconut_match_check_10:  #212 (line in Coconut source)
                    x = _coconut_match_set_name_x  #212 (line in Coconut source)

                    return Left(x)  #212 (line in Coconut source)


            if _coconut_match_check_10 is False:  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[M, B]', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




    if TYPE_CHECKING:  #214 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #214 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #214 (line in Coconut source)
                if _coconut.isinstance(self, Left) or _coconut.isinstance(self, Right):  #214 (line in Coconut source)
                    pass  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #214 (line in Coconut source)
            if _coconut.isinstance(self, Left):  #216 (line in Coconut source)
                return other  #216 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #217 (line in Coconut source)
                e = self  #217 (line in Coconut source)
                return e  #217 (line in Coconut source)

            # (not __alt__ = __mappend__, which would be an attribute that could be set, and
            #  so make Either invariant for pyright)
            raise _coconut.NotImplementedError  #214 (line in Coconut source)
    else:  #214 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Either[_coconut_typevar_L_0, _coconut_typevar_R_0]'}, classdict=_coconut.locals())  #214 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #214 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #214 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
            if not _coconut_match_check_11:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #216 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #216 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Left):  #216 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_61, Left, 'Left', 1)  #216 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_62  #216 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #216 (line in Coconut source)
                            if not _coconut_match_kwargs:  #216 (line in Coconut source)
                                _coconut_match_check_11 = True  #216 (line in Coconut source)
                if _coconut_match_check_11:  #216 (line in Coconut source)
                    other = _coconut_match_set_name_other  #216 (line in Coconut source)

                    return other  #216 (line in Coconut source)

            if not _coconut_match_check_11:  #217 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #217 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Right):  #217 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_64, Right, 'Right', 1)  #217 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #217 (line in Coconut source)
                            if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                _coconut_match_check_11 = True  #217 (line in Coconut source)
                if _coconut_match_check_11:  #217 (line in Coconut source)
                    e = _coconut_match_set_name_e  #217 (line in Coconut source)

                    return e  #217 (line in Coconut source)




            if _coconut_match_check_11 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




    @_coconut_tco  #221 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #221 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #221 (line in Coconut source)


    if TYPE_CHECKING:  #223 (line in Coconut source)
        @_coconut_tco  #223 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #223 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #223 (line in Coconut source)
                if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #223 (line in Coconut source)
                    pass  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #223 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #225 (line in Coconut source)
                x = self.x  #225 (line in Coconut source)
                return fmap(Right, func(x))  #225 (line in Coconut source)
            if _coconut.isinstance(self, Left):  #226 (line in Coconut source)
                e = self  #226 (line in Coconut source)
                return pure(e)  #226 (line in Coconut source)


            raise _coconut.NotImplementedError  #223 (line in Coconut source)
    else:  #223 (line in Coconut source)
        @_coconut_tco  #223 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #223 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #223 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #223 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #223 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
            if not _coconut_match_check_12:  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #225 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #225 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Right):  #225 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_66, Right, 'Right', 1)  #225 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_67  #225 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #225 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_68[0]  #225 (line in Coconut source)
                            if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                _coconut_match_check_12 = True  #225 (line in Coconut source)
                if _coconut_match_check_12:  #225 (line in Coconut source)
                    x = _coconut_match_set_name_x  #225 (line in Coconut source)
                    func = _coconut_match_set_name_func  #225 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Right, func(x))  #225 (line in Coconut source)

            if not _coconut_match_check_12:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #226 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #226 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Left):  #226 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Left, 'Left', 1)  #226 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #226 (line in Coconut source)
                            if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                _coconut_match_check_12 = True  #226 (line in Coconut source)
                if _coconut_match_check_12:  #226 (line in Coconut source)
                    e = _coconut_match_set_name_e  #226 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(e)  #226 (line in Coconut source)



            if _coconut_match_check_12 is False:  #223 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #183 (line in Coconut source)
if TYPE_CHECKING:  #189 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #189 (line in Coconut source)
        __match_args__ = ('x',)  #189 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_L_0') -> 'Left[_coconut_typevar_L_0, _coconut.typing.Any]':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
        @_coconut.property  #189 (line in Coconut source)
        def x(self) -> '_coconut_typevar_L_0':  #189 (line in Coconut source)
            raise _coconut.NotImplementedError()  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #189 (line in Coconut source)
        __slots__ = ()  #189 (line in Coconut source)
class Left(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('x',)  #189 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        x: _coconut_typevar_L_0  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #189 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #189 (line in Coconut source)
        __iter_getitem__ = None  #189 (line in Coconut source)

    def __bool__(self) -> bool:  #190 (line in Coconut source)
        return False  #190 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_R_0]:  #192 (line in Coconut source)
        return []  #192 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #192 (line in Coconut source)

if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #194 (line in Coconut source)
        __match_args__ = ('x',)  #194 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_R_0') -> 'Right[_coconut.typing.Any, _coconut_typevar_R_0]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def x(self) -> '_coconut_typevar_R_0':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
class Right(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('x',)  #194 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        x: _coconut_typevar_R_0  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #194 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #194 (line in Coconut source)
        __iter_getitem__ = None  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #194 (line in Coconut source)

if TYPE_CHECKING:  #183 (line in Coconut source)
    Either: _coconut.typing.TypeAlias = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union_Either.__union_variants__ = (Left, Right)  #183 (line in Coconut source)
    _coconut_union_Either.__union__ = _coconut_union_Either  #183 (line in Coconut source)
    Either = _coconut_union_Either  #183 (line in Coconut source)

if TYPE_CHECKING:  #229 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #229 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #229 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #229 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #229 (line in Coconut source)

        if _coconut.isinstance(e, Left):  #234 (line in Coconut source)
            _coconut_case_x_4 = e.x  #234 (line in Coconut source)
            return left_func(_coconut_case_x_4)  #234 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #235 (line in Coconut source)
            _coconut_case_x_5 = e.x  #235 (line in Coconut source)
            return right_func(_coconut_case_x_5)  #235 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_1):  #236 (line in Coconut source)
            _coconut_case_e_0 = e  #236 (line in Coconut source)
            return either(  #236 (line in Coconut source)
                left_func, right_func, (asTypeOf)(_coconut_case_e_0, Right(())))  #237 (line in Coconut source)


        # Char and String:

        raise _coconut.NotImplementedError  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('0 left_func, right_func, e')  #229 (line in Coconut source)
    def either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #229 (line in Coconut source)
        while True:  #229 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #229 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
            if not _coconut_match_check_13:  #234 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left_func" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2]  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Left):  #234 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_71, Left, 'Left', 1)  #234 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_13 = True  #234 (line in Coconut source)
                if _coconut_match_check_13:  #234 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)

                    return _coconut_tail_call_of(left_func)(x)  #234 (line in Coconut source)

            if not _coconut_match_check_13:  #235 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("right_func" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_args[1]  #235 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2]  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Right):  #235 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_data_fields(_coconut_match_temp_73, Right, 'Right', 1)  #235 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #235 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[0]  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_13 = True  #235 (line in Coconut source)
                if _coconut_match_check_13:  #235 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #235 (line in Coconut source)

                    return _coconut_tail_call_of(right_func)(x)  #235 (line in Coconut source)

            if not _coconut_match_check_13:  #236 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("left_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left_func")  #236 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right_func")  #236 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #236 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_match_temp_75  #236 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_temp_76  #236 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_77, Polymorphic):  #236 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_77  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_13 = True  #236 (line in Coconut source)
                if _coconut_match_check_13:  #236 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #236 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #236 (line in Coconut source)
                    e = _coconut_match_set_name_e  #236 (line in Coconut source)

                    try:  #236 (line in Coconut source)
                        _coconut_tre_check_0 = either is _coconut_recursive_func_1  #236 (line in Coconut source)
                    except _coconut.NameError:  #236 (line in Coconut source)
                        _coconut_tre_check_0 = False  #236 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #236 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (left_func, right_func,  #236 (line in Coconut source)
                            (asTypeOf)(e, Right(())),), {}  #237 (line in Coconut source)
                        continue  #236 (line in Coconut source)
                    else:  #236 (line in Coconut source)
                        return _coconut_tail_call_of(either)(left_func, right_func,  #236 (line in Coconut source)
                            (asTypeOf)(e, Right(())))  #237 (line in Coconut source)






            if _coconut_match_check_13 is False:  #229 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def either[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)
            return None  #229 (line in Coconut source)

    _coconut_recursive_func_1 = either  #229 (line in Coconut source)



Char = str  #243 (line in Coconut source)
String = str  #244 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #250 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #250 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #253 (line in Coconut source)
    return pair[0]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #250 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #257 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #257 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #260 (line in Coconut source)
    return pair[1]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #257 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #264 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #264 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #269 (line in Coconut source)
    return lambda x, y: func((x, y))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #264 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #273 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #273 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #278 (line in Coconut source)
    return lambda pair: (func)(*pair)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #273 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #282 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #282 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #286 (line in Coconut source)
    return (pair[1], pair[0])  #287 (line in Coconut source)


# Miscellaneous functions:


#: id :: a -> a
#: -- Coconut's ident
if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #282 (line in Coconut source)


id = ident  #295 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #298 (line in Coconut source)

def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_C_3]:  #298 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    -- Coconut's f .. g
    """  #303 (line in Coconut source)
    return _coconut_forward_compose(g, f)  #304 (line in Coconut source)


#: apply :: (a -> b) -> a -> b
#: apply = ($)
#: -- Coconut's call; see of for application that curries like Haskell's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #298 (line in Coconut source)


apply = call  #310 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_A_12], x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #313 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #316 (line in Coconut source)
    while True:  #313 (line in Coconut source)
        if cond(x):  #317 (line in Coconut source)
            return x  #318 (line in Coconut source)
        try:  #319 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_2  #319 (line in Coconut source)
        except _coconut.NameError:  #319 (line in Coconut source)
            _coconut_tre_check_0 = False  #319 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #319 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #319 (line in Coconut source)
            continue  #319 (line in Coconut source)
        else:  #319 (line in Coconut source)
            return _coconut_tail_call_of(until)(cond, func, func(x))  #319 (line in Coconut source)
        return None  #313 (line in Coconut source)


_coconut_recursive_func_2 = until  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #313 (line in Coconut source)


class ErrorCall(Exception):  #322 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #325 (line in Coconut source)


class EmptyStructure(ErrorCall, IndexError, ValueError):  #328 (line in Coconut source)
    """
    The ErrorCall raised by a function that needs at least one element (head,
    maximum, foldr1, ...). It's also the IndexError or ValueError that Python's
    own functions would raise.
    """  #333 (line in Coconut source)


def _require_some(name: str, kind: str="list") -> T.NoReturn:  #336 (line in Coconut source)
    """Raise GHC's error for calling a partial function with something empty."""  #337 (line in Coconut source)
    raise EmptyStructure(f"Prelude.{name}: empty {kind}") from None  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require_some)  #336 (line in Coconut source)


class NonTermination(Exception):  #341 (line in Coconut source)
    """
    The exception raised when a value depends on itself (GHC's <<loop>>),
    as when mfix's knot is forced too early.
    """  #345 (line in Coconut source)
    def __str__(self) -> str:  #346 (line in Coconut source)
        return "<<loop>>"  #346 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #346 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #346 (line in Coconut source)

class FixIOException(Exception):  #349 (line in Coconut source)
    """
    The exception raised when fixIO's result is used before the action
    finishes.
    """  #353 (line in Coconut source)
    def __str__(self) -> str:  #354 (line in Coconut source)
        return "cyclic evaluation in fixIO"  #354 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #354 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #354 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #368 (line in Coconut source)
class _Knot():  #357 (line in Coconut source)
    """
    A thunk for a value that's still being computed: mfix passes one to
    its function and ties it to the result, and forcing it before then
    raises the exception it was made with.
    """  #362 (line in Coconut source)
    __slots__ = ("_value", "_exc")  #363 (line in Coconut source)

    def __init__(self, exc: type=NonTermination) -> None:  #365 (line in Coconut source)
        self._exc = exc  # NOQA (a knot is tied once, after it's made)  #366 (line in Coconut source)


    def tie(self, value: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #368 (line in Coconut source)
        self._value = value  # NOQA (a knot is tied once, after it's made)  #369 (line in Coconut source)
        return value  #370 (line in Coconut source)


    def __call__(self) -> T.Any:  #372 (line in Coconut source)
        if not (hasattr)(self, "_value"):  #373 (line in Coconut source)
            raise self._exc()  #374 (line in Coconut source)
        return self._value  #375 (line in Coconut source)


    def __repr__(self) -> str:  #377 (line in Coconut source)
        return "<knot>"  #377 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #377 (line in Coconut source)

def error(msg: str) -> T.NoReturn:  #380 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #383 (line in Coconut source)
    raise ErrorCall(msg)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #380 (line in Coconut source)


def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #387 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #390 (line in Coconut source)
    raise ErrorCall(msg) from None  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #387 (line in Coconut source)


class _Undefined():  #394 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #398 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)

    def __repr__(self) -> str:  #401 (line in Coconut source)
        return "undefined"  #401 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #403 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #404 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #406 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #408 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #409 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #409 (line in Coconut source)

undefined: T.Any = _Undefined()  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #415 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_12) -> _coconut_typevar_B_12:  #415 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #419 (line in Coconut source)
    return y  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #415 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13], arg: _coconut_typevar_A_14) -> _coconut_typevar_B_13:  #423 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(func)(arg)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #423 (line in Coconut source)


__all__ = [  #431 (line in Coconut source)
    "Unit",  #432 (line in Coconut source)
    "Bool",  #433 (line in Coconut source)
    "not_",  #434 (line in Coconut source)
    "otherwise",  #435 (line in Coconut source)
    "Eq",  #436 (line in Coconut source)
    "Ord",  #437 (line in Coconut source)
    "Ordering",  #438 (line in Coconut source)
    "LT",  #439 (line in Coconut source)
    "EQ",  #440 (line in Coconut source)
    "GT",  #441 (line in Coconut source)
    "lt",  #442 (line in Coconut source)
    "eq",  #443 (line in Coconut source)
    "gt",  #444 (line in Coconut source)
    "compare",  #445 (line in Coconut source)
    "max",  #446 (line in Coconut source)
    "min",  #447 (line in Coconut source)
    "Maybe",  #448 (line in Coconut source)
    "Nothing",  #449 (line in Coconut source)
    "Just",  #450 (line in Coconut source)
    "nothing",  #451 (line in Coconut source)
    "maybe",  #452 (line in Coconut source)
    "Either",  #453 (line in Coconut source)
    "Left",  #454 (line in Coconut source)
    "Right",  #455 (line in Coconut source)
    "either",  #456 (line in Coconut source)
    "Char",  #457 (line in Coconut source)
    "String",  #458 (line in Coconut source)
    "fst",  #459 (line in Coconut source)
    "snd",  #460 (line in Coconut source)
    "curry",  #461 (line in Coconut source)
    "uncurry",  #462 (line in Coconut source)
    "swap",  #463 (line in Coconut source)
    "id",  #464 (line in Coconut source)
    "dot",  #465 (line in Coconut source)
    "apply",  #466 (line in Coconut source)
    "until",  #467 (line in Coconut source)
    "ErrorCall",  #468 (line in Coconut source)
    "NonTermination",  #469 (line in Coconut source)
    "FixIOException",  #470 (line in Coconut source)
    "error",  #471 (line in Coconut source)
    "errorWithoutStackTrace",  #472 (line in Coconut source)
    "undefined",  #473 (line in Coconut source)
    "seq",  #474 (line in Coconut source)
    "cbv"]  #475 (line in Coconut source)
