#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd5fa34d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/VectorSets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.VectorSets: sets of vectors, for finding similar ones
(Redis 8).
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
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #10 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #10 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #11 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #12 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #12 (line in Coconut source)
from prelude.Database.Redis.Types import enumerated  #12 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #12 (line in Coconut source)
from prelude.Database.Redis.Types import option  #12 (line in Coconut source)
from prelude.Database.Redis.Types import record  #12 (line in Coconut source)


class _coconut_union_VAddQuantization(_coconut.union_base):  #17 (line in Coconut source)
    """
    data VAddQuantization = VAddNoQuant | VAddQ8 | VAddBin
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VAddNoQuant], _coconut.typing.Type[VAddQ8], _coconut.typing.Type[VAddBin]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VAddQuantization]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('VAddNoQuant', 'VAddQ8', 'VAddBin')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #26 (line in Coconut source)
        def __encode__(self: VAddQuantization) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #26 (line in Coconut source)
                if _coconut.isinstance(self, VAddNoQuant) or _coconut.isinstance(self, VAddQ8) or _coconut.isinstance(self, VAddBin):  #26 (line in Coconut source)
                    pass  #26 (line in Coconut source)
                else:  #26 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #26 (line in Coconut source)
            if _coconut.isinstance(self, VAddNoQuant):  #28 (line in Coconut source)
                return b"NOQUANT"  #28 (line in Coconut source)
            if _coconut.isinstance(self, VAddQ8):  #29 (line in Coconut source)
                return b"Q8"  #29 (line in Coconut source)
            if _coconut.isinstance(self, VAddBin):  #30 (line in Coconut source)
                return b"BIN"  #30 (line in Coconut source)


            raise _coconut.NotImplementedError  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #26 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, VAddNoQuant):  #28 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is VAddNoQuant and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, VAddNoQuant, 'VAddNoQuant', 0)  #28 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)

                    return b"NOQUANT"  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, VAddQ8):  #29 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is VAddQ8 and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, VAddQ8, 'VAddQ8', 0)  #29 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)

                    return b"Q8"  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, VAddBin):  #30 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is VAddBin and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, VAddBin, 'VAddBin', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)

                    return b"BIN"  #30 (line in Coconut source)



            if _coconut_match_check_0 is False:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VAddQuantization = _coconut.class_named(_coconut_py_str('VAddQuantization'))(_coconut_union_VAddQuantization)  #17 (line in Coconut source)
class VAddNoQuant(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddNoQuant", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class VAddQ8(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddQ8", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class VAddBin(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddBin", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    VAddQuantization: _coconut.typing.TypeAlias = VAddNoQuant | VAddQ8 | VAddBin  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_VAddQuantization.__union_variants__ = (VAddNoQuant, VAddQ8, VAddBin)  #17 (line in Coconut source)
    _coconut_union_VAddQuantization.__union__ = _coconut_union_VAddQuantization  #17 (line in Coconut source)
    VAddQuantization = _coconut_union_VAddQuantization  #17 (line in Coconut source)

class VAddOpts(_coconut.NamedTuple("VAddOpts", [("vAddReduceDim", 'Maybe[int]'), ("vAddCas", 'bool'), ("vAddQuantization", 'Maybe[VAddQuantization]'), ("vAddBuildExplorationFactor", 'Maybe[int]'), ("vAddAttributes", 'Maybe[ByteString]'), ("vAddNumLinks", 'Maybe[int]')])):  #33 (line in Coconut source)
    """
    data VAddOpts = VAddOpts {..}
    """  #43 (line in Coconut source)


    #: defaultVAddOpts :: VAddOpts
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('vAddReduceDim', 'vAddCas', 'vAddQuantization', 'vAddBuildExplorationFactor', 'vAddAttributes', 'vAddNumLinks')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        vAddReduceDim: Maybe[int]  #33 (line in Coconut source)
        vAddCas: bool  #33 (line in Coconut source)
        vAddQuantization: Maybe[VAddQuantization]  #33 (line in Coconut source)
        vAddBuildExplorationFactor: Maybe[int]  #33 (line in Coconut source)
        vAddAttributes: Maybe[ByteString]  #33 (line in Coconut source)
        vAddNumLinks: Maybe[int]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vAddReduceDim, vAddCas, vAddQuantization, vAddBuildExplorationFactor, vAddAttributes, vAddNumLinks,) = _coconut.data_field_getters(6)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        vAddReduceDim: Maybe[int]=nothing,  #34 (line in Coconut source)
        vAddCas: bool=False,  #35 (line in Coconut source)
        vAddQuantization: Maybe[VAddQuantization]=nothing,  #36 (line in Coconut source)
        vAddBuildExplorationFactor: Maybe[int]=nothing,  #37 (line in Coconut source)
        vAddAttributes: Maybe[ByteString]=nothing,  #38 (line in Coconut source)
        vAddNumLinks: Maybe[int]=nothing):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vAddReduceDim, vAddCas, vAddQuantization, vAddBuildExplorationFactor, vAddAttributes, vAddNumLinks))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #33 (line in Coconut source)
        _field_defaults = {"vAddReduceDim": __new__.__defaults__[0], "vAddCas": __new__.__defaults__[1], "vAddQuantization": __new__.__defaults__[2], "vAddBuildExplorationFactor": __new__.__defaults__[3], "vAddAttributes": __new__.__defaults__[4], "vAddNumLinks": __new__.__defaults__[5]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vAddReduceDim', 'vAddCas', 'vAddQuantization', 'vAddBuildExplorationFactor', 'vAddAttributes', 'vAddNumLinks'))  #33 (line in Coconut source)

defaultVAddOpts: VAddOpts = VAddOpts()  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


class _coconut_union_VQuantization(_coconut.union_base):  #50 (line in Coconut source)
    """
    data VQuantization = VQuantizationFP32 | VQuantizationBin | VQuantizationQ8
    """  #53 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VQuantizationFP32], _coconut.typing.Type[VQuantizationBin], _coconut.typing.Type[VQuantizationQ8]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VQuantization]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('VQuantizationFP32', 'VQuantizationBin', 'VQuantizationQ8')  #50 (line in Coconut source)

    if TYPE_CHECKING:  #59 (line in Coconut source)
        def __encode__(self: VQuantization) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #59 (line in Coconut source)
                if _coconut.isinstance(self, VQuantizationFP32) or _coconut.isinstance(self, VQuantizationBin) or _coconut.isinstance(self, VQuantizationQ8):  #59 (line in Coconut source)
                    pass  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #59 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationFP32):  #61 (line in Coconut source)
                return b"FP32"  #61 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationBin):  #62 (line in Coconut source)
                return b"BIN"  #62 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationQ8):  #63 (line in Coconut source)
                return b"Q8"  #63 (line in Coconut source)

            raise _coconut.NotImplementedError  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #59 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #59 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #59 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not _coconut_match_check_1:  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, VQuantizationFP32):  #61 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is VQuantizationFP32 and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, VQuantizationFP32, 'VQuantizationFP32', 0)  #61 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)

                    return b"FP32"  #61 (line in Coconut source)

            if not _coconut_match_check_1:  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, VQuantizationBin):  #62 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is VQuantizationBin and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, VQuantizationBin, 'VQuantizationBin', 0)  #62 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)

                    return b"BIN"  #62 (line in Coconut source)

            if not _coconut_match_check_1:  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, VQuantizationQ8):  #63 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is VQuantizationQ8 and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, VQuantizationQ8, 'VQuantizationQ8', 0)  #63 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_1 = True  #63 (line in Coconut source)
                if _coconut_match_check_1:  #63 (line in Coconut source)

                    return b"Q8"  #63 (line in Coconut source)


            if _coconut_match_check_1 is False:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VQuantization]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(  #66 (line in Coconut source)
            _QUANTIZATIONS, r)  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VQuantization = _coconut.class_named(_coconut_py_str('VQuantization'))(_coconut_union_VQuantization)  #50 (line in Coconut source)
class VQuantizationFP32(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationFP32", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class VQuantizationBin(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationBin", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class VQuantizationQ8(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationQ8", ()), _coconut.union_variant):  #56 (line in Coconut source)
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


if TYPE_CHECKING:  #50 (line in Coconut source)
    VQuantization: _coconut.typing.TypeAlias = VQuantizationFP32 | VQuantizationBin | VQuantizationQ8  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_VQuantization.__union_variants__ = (VQuantizationFP32, VQuantizationBin, VQuantizationQ8)  #50 (line in Coconut source)
    _coconut_union_VQuantization.__union__ = _coconut_union_VQuantization  #50 (line in Coconut source)
    VQuantization = _coconut_union_VQuantization  #50 (line in Coconut source)

_QUANTIZATIONS: dict[_coconut.typing.Union[int, bytes], VQuantization] = {  #71 (line in Coconut source)
    b"fp32": VQuantizationFP32(),  #72 (line in Coconut source)
    b"f32": VQuantizationFP32(),  #73 (line in Coconut source)
    b"bin": VQuantizationBin(),  #74 (line in Coconut source)
    b"q8": VQuantizationQ8(),  #75 (line in Coconut source)
    b"int8": VQuantizationQ8()}  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


class VEmbRawResponse(_coconut.NamedTuple("VEmbRawResponse", [("vEmbRawQuantization", 'VQuantization'), ("vEmbRawData", 'bytes'), ("vEmbRawNorm", 'float'), ("vEmbRawRange", 'Maybe[float]')])):  #80 (line in Coconut source)
    """
    data VEmbRawResponse = VEmbRawResponse {..}
    """  #88 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('vEmbRawQuantization', 'vEmbRawData', 'vEmbRawNorm', 'vEmbRawRange')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        vEmbRawQuantization: VQuantization  #80 (line in Coconut source)
        vEmbRawData: bytes  #80 (line in Coconut source)
        vEmbRawNorm: float  #80 (line in Coconut source)
        vEmbRawRange: Maybe[float]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vEmbRawQuantization, vEmbRawData, vEmbRawNorm, vEmbRawRange,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vEmbRawQuantization', 'vEmbRawData', 'vEmbRawNorm', 'vEmbRawRange'))  #80 (line in Coconut source)

class VInfoResponse(_coconut.NamedTuple("VInfoResponse", [("vInfoQuantization", 'Maybe[bytes]'), ("vInfoVectorDim", 'Maybe[int]'), ("vInfoSize", 'Maybe[int]'), ("vInfoMaxLevel", 'Maybe[int]'), ("vInfoUid", 'Maybe[int]'), ("vInfoHnswMaxNodeUid", 'Maybe[int]')])):  #91 (line in Coconut source)
    """
    data VInfoResponse = VInfoResponse {..}
    """  #101 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('vInfoQuantization', 'vInfoVectorDim', 'vInfoSize', 'vInfoMaxLevel', 'vInfoUid', 'vInfoHnswMaxNodeUid')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        vInfoQuantization: Maybe[bytes]  #91 (line in Coconut source)
        vInfoVectorDim: Maybe[int]  #91 (line in Coconut source)
        vInfoSize: Maybe[int]  #91 (line in Coconut source)
        vInfoMaxLevel: Maybe[int]  #91 (line in Coconut source)
        vInfoUid: Maybe[int]  #91 (line in Coconut source)
        vInfoHnswMaxNodeUid: Maybe[int]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vInfoQuantization, vInfoVectorDim, vInfoSize, vInfoMaxLevel, vInfoUid, vInfoHnswMaxNodeUid,) = _coconut.data_field_getters(6)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    @staticmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VInfoResponse]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #104 (line in Coconut source)
            VInfoResponse, [  #105 (line in Coconut source)
                "quant-type",  #107 (line in Coconut source)
                "vector-dim",  #108 (line in Coconut source)
                "size",  #109 (line in Coconut source)
                "max-level",  #110 (line in Coconut source)
                "vset-uid",  #111 (line in Coconut source)
                "hnsw-max-node-uid"],  #112 (line in Coconut source)
            r)  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vInfoQuantization', 'vInfoVectorDim', 'vInfoSize', 'vInfoMaxLevel', 'vInfoUid', 'vInfoHnswMaxNodeUid'))  #104 (line in Coconut source)

class VLinksResponse(_coconut.NamedTuple("VLinksResponse", [("vLinksLayers", '_coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]')])):  #118 (line in Coconut source)
    """
    data VLinksResponse = VLinksResponse {..}
    """  #121 (line in Coconut source)

    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('vLinksLayers',)  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        vLinksLayers: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLinksLayers,) = _coconut.data_field_getters(1)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

    @staticmethod  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VLinksResponse]:  #124 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]  #125 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(VLinksResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]', _coconut_type_expr_0], r))  #125 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLinksLayers',))  #124 (line in Coconut source)

class VLinksWithScoresResponse(_coconut.NamedTuple("VLinksWithScoresResponse", [("vLinksWithScoresLayers", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]')])):  #129 (line in Coconut source)
    """
    data VLinksWithScoresResponse = VLinksWithScoresResponse {..}
    """  #132 (line in Coconut source)

    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('vLinksWithScoresLayers',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        vLinksWithScoresLayers: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLinksWithScoresLayers,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)

    @staticmethod  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VLinksWithScoresResponse]:  #135 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]  #136 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(VLinksWithScoresResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]]', _coconut_type_expr_1], r))  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLinksWithScoresLayers',))  #135 (line in Coconut source)

class _coconut_union_VSimQuery(_coconut.union_base):  #140 (line in Coconut source)
    """
    data VSimQuery = VSimByElement ByteString | VSimByFp32 ByteString |
        VSimByValues (NonEmpty Double)
    """  #144 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VSimByElement], _coconut.typing.Type[VSimByFp32], _coconut.typing.Type[VSimByValues]], ...]]'  #140 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VSimQuery]]'  #140 (line in Coconut source)
    else:  #140 (line in Coconut source)
        _coconut_union_variants = ('VSimByElement', 'VSimByFp32', 'VSimByValues')  #140 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VSimQuery = _coconut.class_named(_coconut_py_str('VSimQuery'))(_coconut_union_VSimQuery)  #140 (line in Coconut source)
class VSimByElement(_coconut_union_VSimQuery, _coconut.NamedTuple("VSimByElement", [("x", 'ByteString')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('x',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        x: ByteString  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #145 (line in Coconut source)
class VSimByFp32(_coconut_union_VSimQuery, _coconut.NamedTuple("VSimByFp32", [("x", 'ByteString')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('x',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        x: ByteString  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #146 (line in Coconut source)
class VSimByValues(_coconut_union_VSimQuery, _coconut.NamedTuple("VSimByValues", [("x", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('x',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        x: _coconut.typing.Sequence[float]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #147 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    VSimQuery: _coconut.typing.TypeAlias = VSimByElement | VSimByFp32 | VSimByValues  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    _coconut_union_VSimQuery.__union_variants__ = (VSimByElement, VSimByFp32, VSimByValues)  #140 (line in Coconut source)
    _coconut_union_VSimQuery.__union__ = _coconut_union_VSimQuery  #140 (line in Coconut source)
    VSimQuery = _coconut_union_VSimQuery  #140 (line in Coconut source)

class VSimOpts(_coconut.NamedTuple("VSimOpts", [("vSimCount", 'Maybe[int]'), ("vSimEpsilon", 'Maybe[float]'), ("vSimEf", 'Maybe[int]'), ("vSimFilter", 'Maybe[ByteString]'), ("vSimFilterEf", 'Maybe[int]'), ("vSimTruth", 'bool'), ("vSimNoThread", 'bool')])):  #150 (line in Coconut source)
    """
    data VSimOpts = VSimOpts {..}
    """  #161 (line in Coconut source)


    #: defaultVSimOpts :: VSimOpts
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('vSimCount', 'vSimEpsilon', 'vSimEf', 'vSimFilter', 'vSimFilterEf', 'vSimTruth', 'vSimNoThread')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        vSimCount: Maybe[int]  #150 (line in Coconut source)
        vSimEpsilon: Maybe[float]  #150 (line in Coconut source)
        vSimEf: Maybe[int]  #150 (line in Coconut source)
        vSimFilter: Maybe[ByteString]  #150 (line in Coconut source)
        vSimFilterEf: Maybe[int]  #150 (line in Coconut source)
        vSimTruth: bool  #150 (line in Coconut source)
        vSimNoThread: bool  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimCount, vSimEpsilon, vSimEf, vSimFilter, vSimFilterEf, vSimTruth, vSimNoThread,) = _coconut.data_field_getters(7)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    def __new__(cls,  #150 (line in Coconut source)
        vSimCount: Maybe[int]=nothing,  #151 (line in Coconut source)
        vSimEpsilon: Maybe[float]=nothing,  #152 (line in Coconut source)
        vSimEf: Maybe[int]=nothing,  #153 (line in Coconut source)
        vSimFilter: Maybe[ByteString]=nothing,  #154 (line in Coconut source)
        vSimFilterEf: Maybe[int]=nothing,  #155 (line in Coconut source)
        vSimTruth: bool=False,  #156 (line in Coconut source)
        vSimNoThread: bool=False):  #157 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vSimCount, vSimEpsilon, vSimEf, vSimFilter, vSimFilterEf, vSimTruth, vSimNoThread))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #150 (line in Coconut source)
        _field_defaults = {"vSimCount": __new__.__defaults__[0], "vSimEpsilon": __new__.__defaults__[1], "vSimEf": __new__.__defaults__[2], "vSimFilter": __new__.__defaults__[3], "vSimFilterEf": __new__.__defaults__[4], "vSimTruth": __new__.__defaults__[5], "vSimNoThread": __new__.__defaults__[6]}  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimCount', 'vSimEpsilon', 'vSimEf', 'vSimFilter', 'vSimFilterEf', 'vSimTruth', 'vSimNoThread'))  #150 (line in Coconut source)

defaultVSimOpts: VSimOpts = VSimOpts()  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


class VSimWithAttribsResult(_coconut.NamedTuple("VSimWithAttribsResult", [("vSimResultElement", 'bytes'), ("vSimResultScore", 'float'), ("vSimResultAttributes", 'Maybe[bytes]')])):  #168 (line in Coconut source)
    """
    data VSimWithAttribsResult = VSimWithAttribsResult {..}
    """  #175 (line in Coconut source)


    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('vSimResultElement', 'vSimResultScore', 'vSimResultAttributes')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        vSimResultElement: bytes  #168 (line in Coconut source)
        vSimResultScore: float  #168 (line in Coconut source)
        vSimResultAttributes: Maybe[bytes]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimResultElement, vSimResultScore, vSimResultAttributes,) = _coconut.data_field_getters(3)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimResultElement', 'vSimResultScore', 'vSimResultAttributes'))  #168 (line in Coconut source)

class VSimWithAttribsResponse(_coconut.NamedTuple("VSimWithAttribsResponse", [("vSimWithAttribsResults", '_coconut.typing.Sequence[VSimWithAttribsResult]')])):  #178 (line in Coconut source)
    """
    data VSimWithAttribsResponse = VSimWithAttribsResponse {..}
    """  #181 (line in Coconut source)

    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('vSimWithAttribsResults',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        vSimWithAttribsResults: _coconut.typing.Sequence[VSimWithAttribsResult]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimWithAttribsResults,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)

    @staticmethod  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VSimWithAttribsResponse]:  #184 (line in Coconut source)
        _coconut_case_match_to_0 = r  #185 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_set_name_rs = _coconut.unmatched  #186 (line in Coconut source)
            rs = _coconut.unmatched  #186 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #186 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #186 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #186 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_14[0]  #186 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_0:  #186 (line in Coconut source)
            rs = _coconut_match_set_name_rs  #186 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #186 (line in Coconut source)
            _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[VSimWithAttribsResult]  #187 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(VSimWithAttribsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[VSimWithAttribsResult]', _coconut_type_expr_2],  #187 (line in Coconut source)
                MultiBulk(Just([  #189 (line in Coconut source)
                    MultiBulk(Just(rs[i:i + 3])) for i in range(0, len(rs), 3)]))))  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
            return _coconut_tail_call_of(Left)(r)  #194 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimWithAttribsResults',))  #194 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def vadd(key: ByteString, vector: _coconut.typing.Sequence[float], element: ByteString) -> Returning[bool]:  #197 (line in Coconut source)
    """
    vadd :: RedisCtx m f => ByteString -> NonEmpty Double -> ByteString -> m (f Bool)
    -- adds a new element to a vector set, or updates its vector if it already
    --  exists
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(vaddOpts)(key, vector, element, defaultVAddOpts)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vadd)  #197 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def vaddOpts(  #206 (line in Coconut source)
    key: ByteString,  #207 (line in Coconut source)
    vector: _coconut.typing.Sequence[float],  #208 (line in Coconut source)
    element: ByteString,  #209 (line in Coconut source)
    opts: VAddOpts  #210 (line in Coconut source)
    ) -> Returning[bool]:  #211 (line in Coconut source)
    """
    vaddOpts :: RedisCtx m f => ByteString -> NonEmpty Double -> ByteString -> VAddOpts -> m (f Bool)
    -- adds a new element to a vector set, or updates its vector if it already
    --  exists
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #217 (line in Coconut source)
        bool, [  #218 (line in Coconut source)
            "VADD",  #220 (line in Coconut source)
            key,  #221 (line in Coconut source)
            *option(opts.vAddReduceDim, "REDUCE"),  #222 (line in Coconut source)
            "VALUES",  #223 (line in Coconut source)
            len(vector),  #224 (line in Coconut source)
            *vector,  #225 (line in Coconut source)
            element,  #226 (line in Coconut source)
            *flag(opts.vAddCas, "CAS"),  #227 (line in Coconut source)
            *option(opts.vAddQuantization),  #228 (line in Coconut source)
            *option(opts.vAddBuildExplorationFactor, "EF"),  #229 (line in Coconut source)
            *option(opts.vAddAttributes, "SETATTR"),  #230 (line in Coconut source)
            *option(opts.vAddNumLinks, "M")])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vaddOpts)  #206 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def vcard(key: ByteString) -> Returning[int]:  #236 (line in Coconut source)
    """
    vcard :: RedisCtx m f => ByteString -> m (f Integer)
    -- return the number of elements in the specified vector set
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["VCARD", key])  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcard)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def vdim(key: ByteString) -> Returning[int]:  #244 (line in Coconut source)
    """
    vdim :: RedisCtx m f => ByteString -> m (f Integer)
    -- return the number of dimensions of the vectors in the specified vector set
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["VDIM", key])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vdim)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def vemb(key: ByteString, element: ByteString) -> Returning[_coconut.typing.Sequence[float]]:  #252 (line in Coconut source)
    """
    vemb :: RedisCtx m f => ByteString -> ByteString -> m (f [Double])
    -- return the approximate vector associated with a given element in the vector
    --  set
    """  #257 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #258 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_3], ["VEMB", key, element])  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vemb)  #252 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def vembRaw(key: ByteString, element: ByteString) -> Returning[Maybe[VEmbRawResponse]]:  #261 (line in Coconut source)
    """
    vembRaw :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VEmbRawResponse))
    -- return the raw internal representation of the vector associated with a given
    --  element in the vector set
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VEmbRawResponse], ["VEMB", key, element, "RAW"])  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vembRaw)  #261 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def vgetattr(key: ByteString, element: ByteString) -> Returning[Maybe[bytes]]:  #270 (line in Coconut source)
    """
    vgetattr :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe ByteString))
    -- retrieve the JSON attributes of an element in a vector set
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["VGETATTR", key, element])  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vgetattr)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def vinfo(key: ByteString) -> Returning[Maybe[VInfoResponse]]:  #278 (line in Coconut source)
    """
    vinfo :: RedisCtx m f => ByteString -> m (f (Maybe VInfoResponse))
    -- return metadata and internal details about a vector set
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VInfoResponse], ["VINFO", key])  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vinfo)  #278 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def vismember(key: ByteString, element: ByteString) -> Returning[bool]:  #286 (line in Coconut source)
    """
    vismember :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- check if an element exists in a vector set
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VISMEMBER", key, element])  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vismember)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def vlinks(key: ByteString, element: ByteString) -> Returning[Maybe[VLinksResponse]]:  #294 (line in Coconut source)
    """
    vlinks :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VLinksResponse))
    -- return the neighbors of a specified element in a vector set
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VLinksResponse], ["VLINKS", key, element])  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlinks)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def vlinksWithScores(  #302 (line in Coconut source)
    key: ByteString,  #303 (line in Coconut source)
    element: ByteString  #304 (line in Coconut source)
    ) -> Returning[Maybe[VLinksWithScoresResponse]]:  #305 (line in Coconut source)
    """
    vlinksWithScores :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VLinksWithScoresResponse))
    -- return the neighbors of a specified element in a vector set together with
    --  their similarity scores
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VLinksWithScoresResponse], ["VLINKS", key, element, "WITHSCORES"])  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlinksWithScores)  #302 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def vrandmember(key: ByteString) -> Returning[Maybe[bytes]]:  #314 (line in Coconut source)
    """
    vrandmember :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- return one random element from a vector set
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["VRANDMEMBER", key])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrandmember)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def vrandmemberCount(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #322 (line in Coconut source)
    """
    vrandmemberCount :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- return one or multiple random elements from a vector set
    """  #326 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #327 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], ["VRANDMEMBER", key, count])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrandmemberCount)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def vrange(key: ByteString, start: ByteString, end: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #330 (line in Coconut source)
    """
    vrange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f [ByteString])
    -- returns elements in a lexicographical range
    """  #334 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #335 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_5], ["VRANGE", key, start, end])  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrange)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def vrangeCount(  #338 (line in Coconut source)
    key: ByteString,  #339 (line in Coconut source)
    start: ByteString,  #340 (line in Coconut source)
    end: ByteString,  #341 (line in Coconut source)
    count: int  #342 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #343 (line in Coconut source)
    """
    vrangeCount :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer -> m (f [ByteString])
    -- returns elements in a lexicographical range
    """  #347 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #348 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_6], ["VRANGE", key, start, end, count])  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrangeCount)  #338 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def vrem(key: ByteString, element: ByteString) -> Returning[bool]:  #351 (line in Coconut source)
    """
    vrem :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- remove an element from a vector set
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VREM", key, element])  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrem)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def vsetattr(  #359 (line in Coconut source)
    key: ByteString,  #360 (line in Coconut source)
    element: ByteString,  #361 (line in Coconut source)
    attributes: ByteString  #362 (line in Coconut source)
    ) -> Returning[bool]:  #363 (line in Coconut source)
    """
    vsetattr :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Bool)
    -- associate or remove the JSON attributes of an element in a vector set
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VSETATTR", key, element, attributes])  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsetattr)  #359 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def vsim(key: ByteString, query: VSimQuery) -> Returning[_coconut.typing.Sequence[bytes]]:  #371 (line in Coconut source)
    """
    vsim :: RedisCtx m f => ByteString -> VSimQuery -> m (f [ByteString])
    -- return elements similar to a given vector or element
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(vsimOpts)(key, query, defaultVSimOpts)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsim)  #371 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    def _vSimQueryArgs(query: VSimQuery) -> T.List[T.Any]:  #379 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #379 (line in Coconut source)
            if _coconut.isinstance(query, VSimByElement) or _coconut.isinstance(query, VSimByFp32) or _coconut.isinstance(query, VSimByValues):  #379 (line in Coconut source)
                pass  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_must_be_total(query)  #379 (line in Coconut source)
        if _coconut.isinstance(query, VSimByElement):  #381 (line in Coconut source)
            element = query.x  #381 (line in Coconut source)
            return ["ELE", element]  #381 (line in Coconut source)
        if _coconut.isinstance(query, VSimByFp32):  #382 (line in Coconut source)
            rawVector = query.x  #382 (line in Coconut source)
            return ["FP32", rawVector]  #382 (line in Coconut source)
        if _coconut.isinstance(query, VSimByValues):  #383 (line in Coconut source)
            values = query.x  #383 (line in Coconut source)
            return ["VALUES", len(values), *values]  #383 (line in Coconut source)


        raise _coconut.NotImplementedError  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_match_params('1 query', {"query": 'VSimQuery', "return": 'T.List[T.Any]'})  #379 (line in Coconut source)
    def _vSimQueryArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not _coconut_match_check_2:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, VSimByElement):  #381 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is VSimByElement and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, VSimByElement, 'VSimByElement', 1)  #381 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_16[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_2 = True  #381 (line in Coconut source)
            if _coconut_match_check_2:  #381 (line in Coconut source)
                element = _coconut_match_set_name_element  #381 (line in Coconut source)

                return ["ELE", element]  #381 (line in Coconut source)

        if not _coconut_match_check_2:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, VSimByFp32):  #382 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is VSimByFp32 and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, VSimByFp32, 'VSimByFp32', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_rawVector = _coconut_match_temp_18[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_2 = True  #382 (line in Coconut source)
            if _coconut_match_check_2:  #382 (line in Coconut source)
                rawVector = _coconut_match_set_name_rawVector  #382 (line in Coconut source)

                return ["FP32", rawVector]  #382 (line in Coconut source)

        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, VSimByValues):  #383 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is VSimByValues and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, VSimByValues, 'VSimByValues', 1)  #383 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_20[0]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_2 = True  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)
                values = _coconut_match_set_name_values  #383 (line in Coconut source)

                return ["VALUES", len(values), *values]  #383 (line in Coconut source)



        if _coconut_match_check_2 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _vSimQueryArgs', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




def _vSimOptsArgs(opts: VSimOpts) -> T.List[T.Any]:  #386 (line in Coconut source)
    return [  #387 (line in Coconut source)
        *option(opts.vSimCount, "COUNT"),  #388 (line in Coconut source)
        *option(opts.vSimEpsilon, "EPSILON"),  #389 (line in Coconut source)
        *option(opts.vSimEf, "EF"),  #390 (line in Coconut source)
        *option(opts.vSimFilter, "FILTER"),  #391 (line in Coconut source)
        *option(opts.vSimFilterEf, "FILTER-EF"),  #392 (line in Coconut source)
        *flag(opts.vSimTruth, "TRUTH"),  #393 (line in Coconut source)
        *flag(opts.vSimNoThread, "NOTHREAD")]  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vSimOptsArgs)  #386 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def vsimOpts(key: ByteString, query: VSimQuery, opts: VSimOpts) -> Returning[_coconut.typing.Sequence[bytes]]:  #398 (line in Coconut source)
    """
    vsimOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f [ByteString])
    -- return elements similar to a given vector or element
    """  #402 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #403 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_7]  #403 (line in Coconut source)
        , ["VSIM", key, *_vSimQueryArgs(query), *_vSimOptsArgs(opts)])  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimOpts)  #398 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def vsimWithScores(key: ByteString, query: VSimQuery) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #408 (line in Coconut source)
    """
    vsimWithScores :: RedisCtx m f => ByteString -> VSimQuery -> m (f [(ByteString, Double)])
    -- return elements similar to a given vector or element together with their
    --  similarity scores
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(vsimWithScoresOpts)(key, query, defaultVSimOpts)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScores)  #408 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def vsimWithScoresOpts(  #417 (line in Coconut source)
    key: ByteString,  #418 (line in Coconut source)
    query: VSimQuery,  #419 (line in Coconut source)
    opts: VSimOpts  #420 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #421 (line in Coconut source)
    """
    vsimWithScoresOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f [(ByteString, Double)])
    -- return elements similar to a given vector or element together with their
    --  similarity scores
    """  #426 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #427 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_8],  #427 (line in Coconut source)
        ["VSIM", key, *_vSimQueryArgs(query), "WITHSCORES", *_vSimOptsArgs(opts)])  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresOpts)  #417 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def vsimWithScoresWithAttribs(  #433 (line in Coconut source)
    key: ByteString,  #434 (line in Coconut source)
    query: VSimQuery  #435 (line in Coconut source)
    ) -> Returning[VSimWithAttribsResponse]:  #436 (line in Coconut source)
    """
    vsimWithScoresWithAttribs :: RedisCtx m f => ByteString -> VSimQuery -> m (f VSimWithAttribsResponse)
    -- return elements similar to a given vector or element together with their
    --  similarity scores and JSON attributes
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(vsimWithScoresWithAttribsOpts)(key, query, defaultVSimOpts)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresWithAttribs)  #433 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def vsimWithScoresWithAttribsOpts(  #445 (line in Coconut source)
    key: ByteString,  #446 (line in Coconut source)
    query: VSimQuery,  #447 (line in Coconut source)
    opts: VSimOpts  #448 (line in Coconut source)
    ) -> Returning[VSimWithAttribsResponse]:  #449 (line in Coconut source)
    """
    vsimWithScoresWithAttribsOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f
        VSimWithAttribsResponse)
    -- return elements similar to a given vector or element together with their
    --  similarity scores and JSON attributes
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #456 (line in Coconut source)
        VSimWithAttribsResponse, [  #457 (line in Coconut source)
            "VSIM",  #459 (line in Coconut source)
            key,  #460 (line in Coconut source)
            *_vSimQueryArgs(query),  #461 (line in Coconut source)
            "WITHSCORES",  #462 (line in Coconut source)
            "WITHATTRIBS",  #463 (line in Coconut source)
            *_vSimOptsArgs(opts)])  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresWithAttribsOpts)  #445 (line in Coconut source)


__all__ = [  #469 (line in Coconut source)
    "VAddQuantization",  #470 (line in Coconut source)
    "VAddNoQuant",  #471 (line in Coconut source)
    "VAddQ8",  #472 (line in Coconut source)
    "VAddBin",  #473 (line in Coconut source)
    "VAddOpts",  #474 (line in Coconut source)
    "defaultVAddOpts",  #475 (line in Coconut source)
    "VQuantization",  #476 (line in Coconut source)
    "VQuantizationFP32",  #477 (line in Coconut source)
    "VQuantizationBin",  #478 (line in Coconut source)
    "VQuantizationQ8",  #479 (line in Coconut source)
    "VEmbRawResponse",  #480 (line in Coconut source)
    "VInfoResponse",  #481 (line in Coconut source)
    "VLinksResponse",  #482 (line in Coconut source)
    "VLinksWithScoresResponse",  #483 (line in Coconut source)
    "VSimQuery",  #484 (line in Coconut source)
    "VSimByElement",  #485 (line in Coconut source)
    "VSimByFp32",  #486 (line in Coconut source)
    "VSimByValues",  #487 (line in Coconut source)
    "VSimOpts",  #488 (line in Coconut source)
    "defaultVSimOpts",  #489 (line in Coconut source)
    "VSimWithAttribsResult",  #490 (line in Coconut source)
    "VSimWithAttribsResponse",  #491 (line in Coconut source)
    "vadd",  #492 (line in Coconut source)
    "vaddOpts",  #493 (line in Coconut source)
    "vcard",  #494 (line in Coconut source)
    "vdim",  #495 (line in Coconut source)
    "vemb",  #496 (line in Coconut source)
    "vembRaw",  #497 (line in Coconut source)
    "vgetattr",  #498 (line in Coconut source)
    "vinfo",  #499 (line in Coconut source)
    "vismember",  #500 (line in Coconut source)
    "vlinks",  #501 (line in Coconut source)
    "vlinksWithScores",  #502 (line in Coconut source)
    "vrandmember",  #503 (line in Coconut source)
    "vrandmemberCount",  #504 (line in Coconut source)
    "vrange",  #505 (line in Coconut source)
    "vrangeCount",  #506 (line in Coconut source)
    "vrem",  #507 (line in Coconut source)
    "vsetattr",  #508 (line in Coconut source)
    "vsim",  #509 (line in Coconut source)
    "vsimOpts",  #510 (line in Coconut source)
    "vsimWithScores",  #511 (line in Coconut source)
    "vsimWithScoresOpts",  #512 (line in Coconut source)
    "vsimWithScoresWithAttribs",  #513 (line in Coconut source)
    "vsimWithScoresWithAttribsOpts"]  #514 (line in Coconut source)
