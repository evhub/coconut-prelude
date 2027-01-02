#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2c3a13a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Histogram/Generic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Generic: histograms, which are bins and a value for each. The
values are always in a tuple here, so this is the same as Data.Histogram.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import builtins as _builtins  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import readFile as _read_file  #11 (line in Coconut source)
from prelude.base.read import read  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import compare  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Ordering  #14 (line in Coconut source)
import prelude.Data.Histogram.Bin as _Bin  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Histogram.Bin")  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Histogram.Bin import *  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Histogram.Bin import Bin  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import Bin2D  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import binEq  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import convertBin  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import CutDirection  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import fromIndex  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import mergeBins  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import nBins  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import nBins2D  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import sliceBin  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin import toIndex  #17 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _merged  #30 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #31 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import maybeValue  #31 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import readBin  #31 (line in Coconut source)
from prelude.Data.Vector import maxIndexBy as _max_index  #32 (line in Coconut source)
from prelude.Data.Vector import minIndexBy as _min_index  #32 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #33 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_S  #33 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Histogram(_coconut.typing.Tuple['_coconut_typevar_B_0', 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]', 'T.Tuple[_coconut_typevar_A_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('bins', 'outside', 'histData')  #36 (line in Coconut source)
        def __new__(cls,  #36 (line in Coconut source)
            bins: '_coconut_typevar_B_0',  #37 (line in Coconut source)
            outside: 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]',  #38 (line in Coconut source)
            histData: 'T.Tuple[_coconut_typevar_A_0, ...]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def bins(self) -> '_coconut_typevar_B_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def outside(self) -> 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def histData(self) -> 'T.Tuple[_coconut_typevar_A_0, ...]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Histogram(_coconut.NamedTuple("Histogram", [("bins", '_coconut_typevar_B_0'), ("outside", 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]'), ("histData", 'T.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Histogram(_coconut_data_fields_Histogram[_coconut_typevar_B_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    data Histogram v bin a
    -- bins, what's in those, and maybe what was below and above all of them. A
    --  Functor, a Foldable over what's in bins, and shown (and read) as text:
    --  a line for the middle of each bin.
    """  #46 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('bins', 'outside', 'histData')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        bins: _coconut_typevar_B_0  #36 (line in Coconut source)
        outside: Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]  #36 (line in Coconut source)
        histData: T.Tuple[_coconut_typevar_A_0, ...]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bins, outside, histData,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __fmap__(self, f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]) -> Histogram[_coconut_typevar_B_0, _coconut_typevar_C_0]:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((f(u), f(o))) for [u, o] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #50 (line in Coconut source)
        else:  #48 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #48 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut.unmatched  #48 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut.unmatched  #48 (line in Coconut source)
                    u = _coconut.unmatched  #50 (line in Coconut source)
                    o = _coconut.unmatched  #50 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #48 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #48 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((u, o))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #48 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((u, o))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_0[0]  #48 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_match_temp_0[1]  #48 (line in Coconut source)
                if _coconut_match_kwargs:  #48 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((u, o))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                u = _coconut_match_set_name_u  #48 (line in Coconut source)
                o = _coconut_match_set_name_o  #48 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #48 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((u, o))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
                return (f(u), f(o))  #50 (line in Coconut source)

        return Histogram(  #48 (line in Coconut source)
            self.bins,  #49 (line in Coconut source)
            self.outside.__fmap__(((lambda _coconut_lambda_arg_0: ([((f(u), f(o))) for [u, o] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #50 (line in Coconut source)
            tuple(_builtins.map(f, self.histData)))  #51 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #54 (line in Coconut source)
        return self.histData  #54 (line in Coconut source)


    def __show__(self) -> str:  #56 (line in Coconut source)
        @_coconut_tco  #63 (line in Coconut source)
        def _coconut_lambda_1(x):  #63 (line in Coconut source)
            if (isinstance)(x, Just):  #63 (line in Coconut source)
                return _coconut_tail_call_of(show)(x.x)  #63 (line in Coconut source)
            return ""  #63 (line in Coconut source)

        _coconut_where_maybe_shown_0 = _coconut_lambda_1  #63 (line in Coconut source)

        return "".join([  #56 (line in Coconut source)
            "# Histogram\n",  #57 (line in Coconut source)
            f"# Underflows = {_coconut_where_maybe_shown_0(underflows(self))}\n",  #58 (line in Coconut source)
            f"# Overflows  = {_coconut_where_maybe_shown_0(overflows(self))}\n",  #59 (line in Coconut source)
            show(self.bins),  #60 (line in Coconut source)
            *(f"{show(x)}\t{show(y)}\n" for x, y in asList(T.cast(T.Any, self)))])  #61 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __readsAs__(binning: T.Any, tp: T.Any) -> T.Any:  #66 (line in Coconut source)
        return lambda s: [(readHistogram(binning, tp, s), ""),] if _header(binning, tp, s) else []  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bins', 'outside', 'histData'))  #67 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _header(binning: T.Any, tp: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any, T.Any]), str])]:  #70 (line in Coconut source)
    """What's below and above the bins, and the bins, and the lines after those."""  #71 (line in Coconut source)
    return _coconut_tail_call_of(readPrec_to_S(_histHeader(binning, tp), 0))(s)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #70 (line in Coconut source)


@do  #75 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
async def _histHeader(binning: T.Any, tp: T.Any) -> ReadPrec[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]:  #76 (line in Coconut source)
    await keyword("Histogram")  #77 (line in Coconut source)
    under = await maybeValue("Underflows", tp)  #78 (line in Coconut source)
    over = await maybeValue("Overflows", tp)  #79 (line in Coconut source)
    bins_ = await readBin(binning)  #80 (line in Coconut source)
    return pure((under, over, bins_))  #81 (line in Coconut source)


# Making and reading them:



_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", bound='Bin', infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def histogram(b: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Histogram[_coconut_typevar_B_1, _coconut_typevar_A_1]:  #87 (line in Coconut source)
    """
    histogram :: (Vector v a, Bin bin) => bin -> v a -> Histogram v bin a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(histogramUO)(b, nothing, xs)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #87 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", bound='Bin', infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def histogramUO(b: _coconut_typevar_B_2, outside: Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2])], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Histogram[_coconut_typevar_B_2, _coconut_typevar_A_2]:  #94 (line in Coconut source)
    """
    histogramUO :: (Vector v a, Bin bin) => bin -> Maybe (a, a) -> v a -> Histogram v bin a
    -- with what's below and above the bins
    """  #98 (line in Coconut source)
    _coconut_where_found_0 = tuple(xs)  #103 (line in Coconut source)


    if len(_coconut_where_found_0) == nBins(b):  #100 (line in Coconut source)
        return Histogram(b, outside, _coconut_where_found_0)  #100 (line in Coconut source)
    return _coconut_tail_call_of(error)("histogramUO: number of bins and vector size doesn't match")  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogramUO)  #94 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #106 (line in Coconut source)

def asList(h: Histogram[Bin[_coconut_typevar_V_0], _coconut_typevar_A_3]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_V_0, _coconut_typevar_A_3])]:  #106 (line in Coconut source)
    """
    asList :: (Vector v a, Bin bin) => Histogram v bin a -> [(BinValue bin, a)]
    -- the middle of each bin, and what's in it
    """  #110 (line in Coconut source)
    return [(fromIndex(h.bins, i), x) for i, x in enumerate(h.histData)]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asList)  #106 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def asVector(h: Histogram[Bin[_coconut_typevar_V_1], _coconut_typevar_A_4]) -> T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_V_1, _coconut_typevar_A_4]), ...]:  #114 (line in Coconut source)
    """
    asVector :: (Bin bin, Vector v a, Vector v (BinValue bin, a)) => Histogram v bin a -> v (BinValue bin, a)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(asList(h))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asVector)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def readHistogram(binning: T.Any, tp: T.Any, s: str) -> Histogram[T.Any, T.Any]:  #121 (line in Coconut source)
    """
    readHistogram :: (Read bin, Read a, Bin bin, Vector v a) => String -> Histogram v bin a
    -- from what show gave, with the types of the bins and of what's in them:
    --  readHistogram(BinD, int, s). (Haskell's fails if the middle of a bin is
    --  shown with a space in it, as in a MaybeBin.)
    """  #127 (line in Coconut source)
    _coconut_case_match_to_0 = _header(binning, tp, s)  #128 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #129 (line in Coconut source)
        _coconut_match_set_name_under = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_over = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_bins_ = _coconut.unmatched  #129 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #129 (line in Coconut source)
        under = _coconut.unmatched  #129 (line in Coconut source)
        over = _coconut.unmatched  #129 (line in Coconut source)
        bins_ = _coconut.unmatched  #129 (line in Coconut source)
        rest = _coconut.unmatched  #129 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #129 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #129 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #129 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #129 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #129 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3):  #129 (line in Coconut source)
                _coconut_match_set_name_under = _coconut_match_temp_2[0]  #129 (line in Coconut source)
                _coconut_match_set_name_over = _coconut_match_temp_2[1]  #129 (line in Coconut source)
                _coconut_match_set_name_bins_ = _coconut_match_temp_2[2]  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
    if _coconut_case_match_check_0:  #129 (line in Coconut source)
        under = _coconut_match_set_name_under  #129 (line in Coconut source)
        over = _coconut_match_set_name_over  #129 (line in Coconut source)
        bins_ = _coconut_match_set_name_bins_  #129 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #129 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [((under, over, bins_), rest)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
        return _coconut_tail_call_of(histogramUO)(  #129 (line in Coconut source)
            bins_,  #130 (line in Coconut source)
            liftA2((_coconut_comma_op), under, over),  #131 (line in Coconut source)
            [read(_second(line), tp) for line in rest.splitlines() if line.strip()])  #132 (line in Coconut source)
    return _coconut_tail_call_of(error)("Cannot parse histogram header")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHistogram)  #121 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    def _second(line: str) -> str:  #137 (line in Coconut source)
        """The second column of a line, which is after a tab, or else after a word."""  #137 (line in Coconut source)

        if "\t" in line.strip():  #140 (line in Coconut source)
            return line.strip().partition("\t")[2]  #140 (line in Coconut source)
        return line.split(None, 1)[1]  #141 (line in Coconut source)


else:  #137 (line in Coconut source)
    @_coconut_match_params('0 line', {"line": 'str', "return": 'str'})  #137 (line in Coconut source)
    def _second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """The second column of a line, which is after a tab, or else after a word."""  #137 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #140 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_3  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                line = _coconut_match_set_name_line  #140 (line in Coconut source)
                if "\t" in line.strip():  #140 (line in Coconut source)

                    return line.strip().partition("\t")[2]  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #141 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_4  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                line = _coconut_match_set_name_line  #141 (line in Coconut source)

                return line.split(None, 1)[1]  #141 (line in Coconut source)



        if _coconut_match_check_0 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _second', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




@_coconut_tco  #144 (line in Coconut source)
def readFileHistogram(  #144 (line in Coconut source)
    binning: T.Any,  #145 (line in Coconut source)
    tp: T.Any,  #146 (line in Coconut source)
    path: str  #147 (line in Coconut source)
    ) -> IO[Histogram[T.Any, T.Any]]:  #148 (line in Coconut source)
    """
    readFileHistogram :: (Read bin, Read a, Bin bin, Vector v a) => FilePath -> IO (Histogram v bin a)
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_read_file(path).__fmap__)(_coconut_partial(readHistogram, binning, tp))  #152 (line in Coconut source)


# Their parts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileHistogram)  #144 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #158 (line in Coconut source)

def bins(h: Histogram[_coconut_typevar_B_3, T.Any]) -> _coconut_typevar_B_3:  #158 (line in Coconut source)
    """
    bins :: Histogram v bin a -> bin
    """  #161 (line in Coconut source)
    return h.bins  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bins)  #158 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #165 (line in Coconut source)

def histData(h: Histogram[T.Any, _coconut_typevar_A_5]) -> T.Tuple[_coconut_typevar_A_5, ...]:  #165 (line in Coconut source)
    """
    histData :: Histogram v bin a -> v a
    """  #168 (line in Coconut source)
    return h.histData  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histData)  #165 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #172 (line in Coconut source)

def outOfRange(h: Histogram[T.Any, _coconut_typevar_A_6]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6])]:  #172 (line in Coconut source)
    """
    outOfRange :: Histogram v bin a -> Maybe (a, a)
    """  #175 (line in Coconut source)
    return h.outside  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outOfRange)  #172 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def underflows(h: Histogram[T.Any, _coconut_typevar_A_7]) -> Maybe[_coconut_typevar_A_7]:  #179 (line in Coconut source)
    """
    underflows :: Histogram v bin a -> Maybe a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(h.outside.__fmap__)(_coconut.operator.itemgetter((0)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(underflows)  #179 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def overflows(h: Histogram[T.Any, _coconut_typevar_A_8]) -> Maybe[_coconut_typevar_A_8]:  #186 (line in Coconut source)
    """
    overflows :: Histogram v bin a -> Maybe a
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(h.outside.__fmap__)(_coconut.operator.itemgetter((1)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overflows)  #186 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #193 (line in Coconut source)
class _coconut_union_HistIndex(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_2]):  #193 (line in Coconut source)
    """
    data HistIndex b = Index Int | Value (BinValue b) | First | Last
    -- which bin is meant: by its index, by a value in it, or at either end
    """  #197 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_HistIndex[_coconut.typing.Any]], ...]]'  #193 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HistIndex[_coconut.typing.Any]]]'  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_union_variants = ('Index', 'Value', 'First', 'Last')  #193 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HistIndex = _coconut.class_named(_coconut_py_str('HistIndex'))(_coconut_union_HistIndex)  #193 (line in Coconut source)
if TYPE_CHECKING:  #198 (line in Coconut source)
    class _coconut_data_fields_Index(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_2]):  #198 (line in Coconut source)
        __match_args__ = ('i',)  #198 (line in Coconut source)
        def __new__(cls, i: 'int') -> 'Index[_coconut.typing.Any]':  #198 (line in Coconut source)
            raise _coconut.NotImplementedError()  #198 (line in Coconut source)
        @_coconut.property  #198 (line in Coconut source)
        def i(self) -> 'int':  #198 (line in Coconut source)
            raise _coconut.NotImplementedError()  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    class _coconut_data_fields_Index(_coconut.NamedTuple("Index", [("i", 'int')]), _coconut.typing.Generic[_coconut_typevar_V_2]):  #198 (line in Coconut source)
        __slots__ = ()  #198 (line in Coconut source)
class Index(_coconut_union_HistIndex[_coconut_typevar_V_2], _coconut_data_fields_Index[_coconut_typevar_V_2], _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('i',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        i: int  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (i,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('i',))  #198 (line in Coconut source)
if TYPE_CHECKING:  #199 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.Tuple['_coconut_typevar_V_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_2]):  #199 (line in Coconut source)
        __match_args__ = ('x',)  #199 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_V_2'):  #199 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #199 (line in Coconut source)
        @_coconut.property  #199 (line in Coconut source)
        def x(self) -> '_coconut_typevar_V_2':  #199 (line in Coconut source)
            raise _coconut.NotImplementedError()  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.NamedTuple("Value", [("x", '_coconut_typevar_V_2')]), _coconut.typing.Generic[_coconut_typevar_V_2]):  #199 (line in Coconut source)
        __slots__ = ()  #199 (line in Coconut source)
class Value(_coconut_union_HistIndex[_coconut_typevar_V_2], _coconut_data_fields_Value[_coconut_typevar_V_2], _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('x',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        x: _coconut_typevar_V_2  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #199 (line in Coconut source)
class First(_coconut_union_HistIndex[_coconut_typevar_V_2], _coconut.collections.namedtuple("First", ()), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

class Last(_coconut_union_HistIndex[_coconut_typevar_V_2], _coconut.collections.namedtuple("Last", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)



if TYPE_CHECKING:  #193 (line in Coconut source)
    HistIndex: _coconut.typing.TypeAlias = _coconut.typing.Union[Index[_coconut_typevar_V_2], Value[_coconut_typevar_V_2], First[_coconut_typevar_V_2], Last[_coconut_typevar_V_2]]  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    _coconut_union_HistIndex.__union_variants__ = (Index, Value, First, Last)  #193 (line in Coconut source)
    _coconut_union_HistIndex.__union__ = _coconut_union_HistIndex  #193 (line in Coconut source)
    HistIndex = _coconut_union_HistIndex  #193 (line in Coconut source)

if TYPE_CHECKING:  #204 (line in Coconut source)
    _coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def histIndex(b: Bin[_coconut_typevar_V_3], at: HistIndex[_coconut_typevar_V_3]) -> int:  #204 (line in Coconut source)
        """
    histIndex :: Bin b => b -> HistIndex b -> Int
    """  #204 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #204 (line in Coconut source)
            if _coconut.isinstance(at, Index) or _coconut.isinstance(at, Value) or _coconut.isinstance(at, First) or _coconut.isinstance(at, Last):  #204 (line in Coconut source)
                pass  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(at)  #204 (line in Coconut source)
        if _coconut.isinstance(at, Index):  #209 (line in Coconut source)
            i = at.i  #209 (line in Coconut source)
            return i  #209 (line in Coconut source)
        if _coconut.isinstance(at, Value):  #210 (line in Coconut source)
            x = at.x  #210 (line in Coconut source)
            return toIndex(b, x)  #210 (line in Coconut source)
        if _coconut.isinstance(at, First):  #211 (line in Coconut source)
            return 0  #211 (line in Coconut source)
        if _coconut.isinstance(at, Last):  #212 (line in Coconut source)
            return nBins(b) - 1  #212 (line in Coconut source)


        raise _coconut.NotImplementedError  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('2 b, at', {"return": 'int'})  #204 (line in Coconut source)
    def histIndex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """
    histIndex :: Bin b => b -> HistIndex b -> Int
    """  #204 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        if not _coconut_match_check_1:  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Index if TYPE_CHECKING or _coconut_type(Index) is _coconut_type else _coconut_checkable(Index)):  #209 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Index and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Index, 'Index', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_6[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                i = _coconut_match_set_name_i  #209 (line in Coconut source)

                return i  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("b" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Value if TYPE_CHECKING or _coconut_type(Value) is _coconut_type else _coconut_checkable(Value)):  #210 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Value and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Value, 'Value', 1)  #210 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                b = _coconut_match_set_name_b  #210 (line in Coconut source)
                x = _coconut_match_set_name_x  #210 (line in Coconut source)

                return _coconut_tail_call_of(toIndex)(b, x)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #211 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is First and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, First, 'First', 0)  #211 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)

                return 0  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("b" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Last if TYPE_CHECKING or _coconut_type(Last) is _coconut_type else _coconut_checkable(Last)):  #212 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Last and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Last, 'Last', 0)  #212 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                b = _coconut_match_set_name_b  #212 (line in Coconut source)

                return nBins(b) - 1  #212 (line in Coconut source)



        if _coconut_match_check_1 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def histIndex[V]', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def at(h: Histogram[Bin[_coconut_typevar_V_4], _coconut_typevar_A_9], i: HistIndex[_coconut_typevar_V_4]) -> _coconut_typevar_A_9:  #215 (line in Coconut source)
    """
    at :: (Bin bin, Vector v a) => Histogram v bin a -> HistIndex bin -> a
    """  #218 (line in Coconut source)
    _coconut_where_k_0 = histIndex(h.bins, i)  #223 (line in Coconut source)


    if 0 <= _coconut_where_k_0 < len(h.histData):  #220 (line in Coconut source)
        return h.histData[_coconut_where_k_0]  #220 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"at: index out of bounds {(_coconut_where_k_0, len(h.histData))}")  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #215 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def atV(h: Histogram[Bin[_coconut_typevar_V_5], _coconut_typevar_A_10], x: _coconut_typevar_V_5) -> _coconut_typevar_A_10:  #226 (line in Coconut source)
    """
    atV :: (Bin bin, Vector v a) => Histogram v bin a -> BinValue bin -> a
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(at)(h, Value(x))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atV)  #226 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def atI(h: Histogram[T.Any, _coconut_typevar_A_11], i: int) -> _coconut_typevar_A_11:  #233 (line in Coconut source)
    """
    atI :: (Bin bin, Vector v a) => Histogram v bin a -> Int -> a
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(at)(h, Index(i))  #237 (line in Coconut source)


# Changing what's in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atI)  #233 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def map(f: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_C_1], h: Histogram[_coconut_typevar_B_4, _coconut_typevar_A_12]) -> Histogram[_coconut_typevar_B_4, _coconut_typevar_C_1]:  #243 (line in Coconut source)
    """
    map :: (Vector v a, Vector v b) => (a -> b) -> Histogram v bin a -> Histogram v bin b
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(h.__fmap__)(f)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #243 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #250 (line in Coconut source)

def bmap(f: _coconut.typing.Callable[[_coconut_typevar_V_6, _coconut_typevar_A_13], _coconut_typevar_C_2], h: Histogram[Bin[_coconut_typevar_V_6], _coconut_typevar_A_13]) -> Histogram[T.Any, _coconut_typevar_C_2]:  #250 (line in Coconut source)
    """
    bmap :: (Vector v a, Vector v b, Bin bin) => (BinValue bin -> a -> b) -> Histogram v bin a -> Histogram v bin b
    -- with the middle of each bin. There's nothing outside of the result's
    --  bins, since that has no middle.
    """  #255 (line in Coconut source)
    return Histogram(h.bins, nothing, tuple((f(x, y) for x, y in asList(h))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmap)  #250 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def mapData(f: _coconut.typing.Callable[[T.Tuple[_coconut_typevar_A_14, ...]], _coconut.typing.Iterable[_coconut_typevar_C_3]], h: Histogram[_coconut_typevar_B_5, _coconut_typevar_A_14]) -> Histogram[_coconut_typevar_B_5, _coconut_typevar_C_3]:  #259 (line in Coconut source)
    """
    mapData :: (Vector v a, Vector u b, Bin bin) => (v a -> u b) -> Histogram v bin a -> Histogram u bin b
    """  #262 (line in Coconut source)
    _coconut_where_found_1 = tuple(f(h.histData))  #267 (line in Coconut source)


    if len(_coconut_where_found_1) == len(h.histData):  #264 (line in Coconut source)
        return Histogram(h.bins, nothing, _coconut_where_found_1)  #264 (line in Coconut source)
    return _coconut_tail_call_of(error)("mapData: vector length changed")  #265 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapData)  #259 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def zip(  #270 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_C_4], _coconut_typevar_D_0],  #271 (line in Coconut source)
    h: Histogram[_coconut_typevar_B_6, _coconut_typevar_A_15],  #272 (line in Coconut source)
    k: Histogram[_coconut_typevar_B_6, _coconut_typevar_C_4]  #273 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_B_6, _coconut_typevar_D_0]:  #274 (line in Coconut source)
    """
    zip :: (BinEq bin, Vector v a, Vector v b, Vector v c) => (a -> b -> c) -> Histogram v bin a -> Histogram v bin b -> Histogram v bin c
    -- an error if their bins aren't the same
    """  #278 (line in Coconut source)
    _coconut_case_match_to_1 = zipSafe(f, h, k)  #279 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #280 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #280 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #280 (line in Coconut source)
        found = _coconut.unmatched  #280 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #280 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #280 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_13[0]  #280 (line in Coconut source)
            _coconut_case_match_check_1 = True  #280 (line in Coconut source)
    if _coconut_case_match_check_1:  #280 (line in Coconut source)
        found = _coconut_match_set_name_found  #280 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #280 (line in Coconut source)
        return found  #280 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #281 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #281 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #281 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #281 (line in Coconut source)
                _coconut_case_match_check_1 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #281 (line in Coconut source)
            return _coconut_tail_call_of(error)("zip: bins are different")  #281 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #279 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #279 (line in Coconut source)
                _coconut.match_already_handled()  #279 (line in Coconut source)
            else:  #279 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #279 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #279 (line in Coconut source)

    raise _coconut_MatchError('match zipSafe(f, h, k):', _coconut_case_match_to_1)  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #270 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def zipSafe(  #284 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_C_5], _coconut_typevar_D_1],  #285 (line in Coconut source)
    h: Histogram[_coconut_typevar_B_7, _coconut_typevar_A_16],  #286 (line in Coconut source)
    k: Histogram[_coconut_typevar_B_7, _coconut_typevar_C_5]  #287 (line in Coconut source)
    ) -> Maybe[Histogram[_coconut_typevar_B_7, _coconut_typevar_D_1]]:  #288 (line in Coconut source)
    """
    zipSafe :: (BinEq bin, Vector v a, Vector v b, Vector v c) => (a -> b -> c) -> Histogram v bin a -> Histogram v bin b -> Maybe (Histogram v bin c)
    """  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((f(u, v), f(o, p))) for [u, o] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [v, p] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #292 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_u = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_o = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #292 (line in Coconut source)
                u = _coconut.unmatched  #296 (line in Coconut source)
                o = _coconut.unmatched  #296 (line in Coconut source)
                v = _coconut.unmatched  #296 (line in Coconut source)
                p = _coconut.unmatched  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((u, o), (v, p))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0]  #292 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[1]  #292 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((u, o), (v, p))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((u, o), (v, p))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_set_name_u = _coconut_match_temp_15[0]  #292 (line in Coconut source)
            _coconut_match_set_name_o = _coconut_match_temp_15[1]  #292 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #292 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_16[1]  #292 (line in Coconut source)
            if _coconut_match_kwargs:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((u, o), (v, p))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            u = _coconut_match_set_name_u  #292 (line in Coconut source)
            o = _coconut_match_set_name_o  #292 (line in Coconut source)
            v = _coconut_match_set_name_v  #292 (line in Coconut source)
            p = _coconut_match_set_name_p  #292 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((u, o), (v, p))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
            return (f(u, v), f(o, p))  #296 (line in Coconut source)

    if binEq(T.cast(T.Any, h.bins), T.cast(T.Any, k.bins)):  #300 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Histogram(  #293 (line in Coconut source)
                h.bins,  #294 (line in Coconut source)
                T.cast(T.Any, liftA2(  #295 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((f(u, v), f(o, p))) for [u, o] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [v, p] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), h.outside, k.outside)),  #296 (line in Coconut source)
                tuple(_builtins.map(f, h.histData, k.histData))))  #298 (line in Coconut source)
    return nothing  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSafe)  #284 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #305 (line in Coconut source)

def convert(h: Histogram[_coconut_typevar_B_8, _coconut_typevar_A_17]) -> Histogram[_coconut_typevar_B_8, _coconut_typevar_A_17]:  #305 (line in Coconut source)
    """
    convert :: (Vector v a, Vector w a) => Histogram v bin a -> Histogram w bin a
    -- (nothing changes, since there's only one type of vectors)
    """  #309 (line in Coconut source)
    return h  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #305 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def convertBinning(tp: T.Any, h: Histogram[T.Any, _coconut_typevar_A_18]) -> Histogram[T.Any, _coconut_typevar_A_18]:  #313 (line in Coconut source)
    """
    convertBinning :: (ConvertBin bin bin', Vector v a) => Histogram v bin a -> Histogram v bin' a
    -- with the type that the bins should have: convertBinning(BinD, h)
    """  #317 (line in Coconut source)
    _coconut_where_found_2 = convertBin(tp, h.bins)  #322 (line in Coconut source)


    # Folding them:


    if nBins(_coconut_where_found_2) == nBins(h.bins):  #319 (line in Coconut source)
        return Histogram(_coconut_where_found_2, h.outside, h.histData)  #319 (line in Coconut source)
    return _coconut_tail_call_of(error)("convertBinning: invalid ConvertBin instance")  #320 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertBinning)  #313 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def foldl(f: _coconut.typing.Callable[[_coconut_typevar_C_6, _coconut_typevar_A_19], _coconut_typevar_C_6], x0: _coconut_typevar_C_6, h: Histogram[T.Any, _coconut_typevar_A_19]) -> _coconut_typevar_C_6:  #328 (line in Coconut source)
    """
    foldl :: Vector v a => (b -> a -> b) -> b -> Histogram v bin a -> b
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(f, h.histData, x0)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #328 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def bfoldl(f: _coconut.typing.Callable[[_coconut_typevar_C_7, _coconut_typevar_V_7, _coconut_typevar_A_20], _coconut_typevar_C_7], x0: _coconut_typevar_C_7, h: Histogram[Bin[_coconut_typevar_V_7], _coconut_typevar_A_20]) -> _coconut_typevar_C_7:  #335 (line in Coconut source)
    """
    bfoldl :: (Bin bin, Vector v a) => (b -> BinValue bin -> a -> b) -> b -> Histogram v bin a -> b
    """  #338 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        _coconut_lambda_3 = (lambda acc, _coconut_lambda_arg_1: ([(f(acc, x, y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #339 (line in Coconut source)
    else:  #339 (line in Coconut source)
        @_coconut_tco  #339 (line in Coconut source)
        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #339 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #339 (line in Coconut source)
                acc = _coconut.unmatched  #339 (line in Coconut source)
                x = _coconut.unmatched  #339 (line in Coconut source)
                y = _coconut.unmatched  #339 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #339 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_match_args[0]  #339 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[1]  #339 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #339 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #339 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_17[1]  #339 (line in Coconut source)
            if _coconut_match_kwargs:  #339 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (acc, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #339 (line in Coconut source)
            acc = _coconut_match_set_name_acc  #339 (line in Coconut source)
            x = _coconut_match_set_name_x  #339 (line in Coconut source)
            y = _coconut_match_set_name_y  #339 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #339 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)
            return _coconut_tail_call_of(f)(acc, x, y)  #339 (line in Coconut source)

    return _coconut_tail_call_of(reduce)((((lambda acc, _coconut_lambda_arg_1: ([(f(acc, x, y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), asList(h), x0)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfoldl)  #335 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #342 (line in Coconut source)

def sum(h: Histogram[T.Any, _coconut_typevar_A_21]) -> _coconut_typevar_A_21:  #342 (line in Coconut source)
    """
    sum :: (Vector v a, Num a) => Histogram v bin a -> a
    -- without what's outside of the bins
    """  #346 (line in Coconut source)
    return T.cast(T.Any, _builtins.sum(T.cast(T.Any, h.histData)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #342 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def minIndexBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_22, _coconut_typevar_A_22], Ordering], h: Histogram[T.Any, _coconut_typevar_A_22]) -> int:  #350 (line in Coconut source)
    """
    minIndexBy :: Vector v a => (a -> a -> Ordering) -> Histogram v bin a -> Int
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(_min_index)(cmp, h.histData)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndexBy)  #350 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def maxIndexBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_23, _coconut_typevar_A_23], Ordering], h: Histogram[T.Any, _coconut_typevar_A_23]) -> int:  #357 (line in Coconut source)
    """
    maxIndexBy :: Vector v a => (a -> a -> Ordering) -> Histogram v bin a -> Int
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_max_index)(cmp, h.histData)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndexBy)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def minIndex(h: Histogram[T.Any, T.Any]) -> int:  #364 (line in Coconut source)
    """
    minIndex :: (Ord a, Vector v a) => Histogram v bin a -> Int
    -- the first index of the least
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(minIndexBy)(compare, h)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #364 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def maxIndex(h: Histogram[T.Any, T.Any]) -> int:  #372 (line in Coconut source)
    """
    maxIndex :: (Ord a, Vector v a) => Histogram v bin a -> Int
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(maxIndexBy)(compare, h)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #372 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #379 (line in Coconut source)

def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_24, _coconut_typevar_A_24], Ordering], h: Histogram[T.Any, _coconut_typevar_A_24]) -> _coconut_typevar_A_24:  #379 (line in Coconut source)
    """
    minimumBy :: Vector v a => (a -> a -> Ordering) -> Histogram v bin a -> a
    """  #382 (line in Coconut source)
    return h.histData[minIndexBy(cmp, h)]  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #379 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #386 (line in Coconut source)

def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_25, _coconut_typevar_A_25], Ordering], h: Histogram[T.Any, _coconut_typevar_A_25]) -> _coconut_typevar_A_25:  #386 (line in Coconut source)
    """
    maximumBy :: Vector v a => (a -> a -> Ordering) -> Histogram v bin a -> a
    """  #389 (line in Coconut source)
    return h.histData[maxIndexBy(cmp, h)]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #386 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #393 (line in Coconut source)

def minimum(h: Histogram[T.Any, _coconut_typevar_A_26]) -> _coconut_typevar_A_26:  #393 (line in Coconut source)
    """
    minimum :: (Vector v a, Ord a) => Histogram v bin a -> a
    """  #396 (line in Coconut source)
    return h.histData[minIndex(h)]  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #393 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #400 (line in Coconut source)

def maximum(h: Histogram[T.Any, _coconut_typevar_A_27]) -> _coconut_typevar_A_27:  #400 (line in Coconut source)
    """
    maximum :: (Vector v a, Ord a) => Histogram v bin a -> a
    """  #403 (line in Coconut source)
    return h.histData[maxIndex(h)]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #400 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def minBinBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_28, _coconut_typevar_A_28], Ordering], h: Histogram[Bin[_coconut_typevar_V_8], _coconut_typevar_A_28]) -> _coconut_typevar_V_8:  #407 (line in Coconut source)
    """
    minBinBy :: (Bin bin, Vector v a) => (a -> a -> Ordering) -> Histogram v bin a -> BinValue bin
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(fromIndex)(h.bins, minIndexBy(cmp, h))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minBinBy)  #407 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def maxBinBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_29, _coconut_typevar_A_29], Ordering], h: Histogram[Bin[_coconut_typevar_V_9], _coconut_typevar_A_29]) -> _coconut_typevar_V_9:  #414 (line in Coconut source)
    """
    maxBinBy :: (Bin bin, Vector v a) => (a -> a -> Ordering) -> Histogram v bin a -> BinValue bin
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(fromIndex)(h.bins, maxIndexBy(cmp, h))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxBinBy)  #414 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def minBin(h: Histogram[Bin[_coconut_typevar_V_10], T.Any]) -> _coconut_typevar_V_10:  #421 (line in Coconut source)
    """
    minBin :: (Bin bin, Ord a, Vector v a) => Histogram v bin a -> BinValue bin
    -- the middle of the bin with the least in it
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(fromIndex)(h.bins, minIndex(h))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minBin)  #421 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #429 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def maxBin(h: Histogram[Bin[_coconut_typevar_V_11], T.Any]) -> _coconut_typevar_V_11:  #429 (line in Coconut source)
    """
    maxBin :: (Bin bin, Ord a, Vector v a) => Histogram v bin a -> BinValue bin
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(fromIndex)(h.bins, maxIndex(h))  #433 (line in Coconut source)


# Parts of them, and fewer bins:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxBin)  #429 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", bound='Bin', infer_variance=True)  #439 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #439 (line in Coconut source)

def slice(  #439 (line in Coconut source)
    start: HistIndex[T.Any],  #440 (line in Coconut source)
    end: HistIndex[T.Any],  #441 (line in Coconut source)
    h: Histogram[_coconut_typevar_B_9, _coconut_typevar_A_30]  #442 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_B_9, _coconut_typevar_A_30]:  #443 (line in Coconut source)
    """
    slice :: (SliceableBin bin, Vector v a) => HistIndex bin -> HistIndex bin -> Histogram v bin a -> Histogram v bin a
    -- from one bin to another, with both
    """  #447 (line in Coconut source)
    _coconut_where_i_0 = max(0, histIndex(h.bins, start))  #453 (line in Coconut source)
    _coconut_where_j_0 = min(nBins(h.bins) - 1, histIndex(h.bins, end))  #454 (line in Coconut source)


    return Histogram(  #448 (line in Coconut source)
        T.cast(T.Any, sliceBin(_coconut_where_i_0, _coconut_where_j_0, T.cast(T.Any, h.bins))),  #449 (line in Coconut source)
        nothing,  #450 (line in Coconut source)
        h.histData[_coconut_where_i_0:_coconut_where_j_0 + 1])  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #439 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #457 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def rebin(  #457 (line in Coconut source)
    cut: CutDirection,  #458 (line in Coconut source)
    k: int,  #459 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_A_31], _coconut_typevar_A_31],  #460 (line in Coconut source)
    h: Histogram[_coconut_typevar_B_10, _coconut_typevar_A_31]  #461 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_B_10, _coconut_typevar_A_31]:  #462 (line in Coconut source)
    """
    rebin :: (MergeableBin bin, Vector v a) => CutDirection -> Int -> (a -> a -> a) -> Histogram v bin a -> Histogram v bin a
    -- makes one bin of every k. Those that are left over are dropped on one
    --  side; but if there are fewer than k at all, they're one bin (which
    --  fails in Haskell).
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_rebinned)(cut, k, _coconut_partial(reduce, f), h)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebin)  #457 (line in Coconut source)


_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #472 (line in Coconut source)
_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #472 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def rebinFold(  #472 (line in Coconut source)
    cut: CutDirection,  #473 (line in Coconut source)
    k: int,  #474 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_C_8, _coconut_typevar_A_32], _coconut_typevar_C_8],  #475 (line in Coconut source)
    x0: _coconut_typevar_C_8,  #476 (line in Coconut source)
    h: Histogram[_coconut_typevar_B_11, _coconut_typevar_A_32]  #477 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_B_11, _coconut_typevar_C_8]:  #478 (line in Coconut source)
    """
    rebinFold :: (MergeableBin bin, Vector v a, Vector v b) => CutDirection -> Int -> (b -> a -> b) -> b -> Histogram v bin a -> Histogram v bin b
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_rebinned)(cut, k, (_coconut_complex_partial(reduce, {0: f, 2: x0}, 3, ())), h)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rebinFold)  #472 (line in Coconut source)


def _rebinned(  #485 (line in Coconut source)
    cut: CutDirection,  #486 (line in Coconut source)
    k: int,  #487 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #488 (line in Coconut source)
    h: Histogram[T.Any, T.Any]  #489 (line in Coconut source)
    ) -> Histogram[T.Any, T.Any]:  #490 (line in Coconut source)
    _coconut_where_xs_0 = h.histData  #496 (line in Coconut source)
    _coconut_where_found_3 = mergeBins(cut, k, h.bins)  #497 (line in Coconut source)
    _coconut_where_size_0 = max(1, min(k, len(_coconut_where_xs_0)))  #498 (line in Coconut source)
    _coconut_where_off_0, _coconut_where_n_0 = _merged(cut, _coconut_where_size_0, len(_coconut_where_xs_0))  #499 (line in Coconut source)


    # In two dimensions:


    return Histogram(  #491 (line in Coconut source)
        _coconut_where_found_3,  #492 (line in Coconut source)
        nothing,  #493 (line in Coconut source)
        tuple((f(_coconut_where_xs_0[_coconut_where_off_0 + i * _coconut_where_size_0:_coconut_where_off_0 + (i + 1) * _coconut_where_size_0]) for i in range(_coconut_where_n_0))))  #494 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebinned)  #485 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _in_range(i: int, n: int) -> int:  #505 (line in Coconut source)
    if 0 <= i < n:  #506 (line in Coconut source)
        return i  #506 (line in Coconut source)
    return _coconut_tail_call_of(error)("sliceAlong: bad index")  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_range)  #505 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #509 (line in Coconut source)

def sliceAlongX(  #509 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut_typevar_A_33],  #510 (line in Coconut source)
    y: HistIndex[T.Any]  #511 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_X_0, _coconut_typevar_A_33]:  #512 (line in Coconut source)
    """
    sliceAlongX :: (Vector v a, Bin bX, Bin bY) => Histogram v (Bin2D bX bY) a -> HistIndex bY -> Histogram v bX a
    -- what's at one place on the other axis
    """  #516 (line in Coconut source)
    _coconut_where_nx_0, _coconut_where_ny_0 = nBins2D(h.bins)  #518 (line in Coconut source)
    _coconut_where_iy_0 = _in_range(histIndex(T.cast(T.Any, h.bins.binY), y), _coconut_where_ny_0)  #519 (line in Coconut source)


    return Histogram(h.bins.binX, nothing, h.histData[_coconut_where_nx_0 * _coconut_where_iy_0:_coconut_where_nx_0 * (_coconut_where_iy_0 + 1)])  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliceAlongX)  #509 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #522 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #522 (line in Coconut source)
_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #522 (line in Coconut source)

def sliceAlongY(  #522 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_1, _coconut_typevar_Y_1], _coconut_typevar_A_34],  #523 (line in Coconut source)
    x: HistIndex[T.Any]  #524 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_Y_1, _coconut_typevar_A_34]:  #525 (line in Coconut source)
    """
    sliceAlongY :: (Vector v a, Bin bX, Bin bY) => Histogram v (Bin2D bX bY) a -> HistIndex bX -> Histogram v bY a
    """  #528 (line in Coconut source)
    _coconut_where_nx_1 = nBins2D(h.bins)[0]  #530 (line in Coconut source)
    _coconut_where_ix_0 = _in_range(histIndex(T.cast(T.Any, h.bins.binX), x), _coconut_where_nx_1)  #531 (line in Coconut source)


    return Histogram(h.bins.binY, nothing, h.histData[_coconut_where_ix_0::_coconut_where_nx_1])  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliceAlongY)  #522 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #534 (line in Coconut source)
_coconut_typevar_Y_2 = _coconut.typing.TypeVar("_coconut_typevar_Y_2", infer_variance=True)  #534 (line in Coconut source)
_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #534 (line in Coconut source)

def listSlicesAlongX(  #534 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_2, _coconut_typevar_Y_2], _coconut_typevar_A_35]  #535 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Any, Histogram[_coconut_typevar_X_2, _coconut_typevar_A_35]])]:  #536 (line in Coconut source)
    """
    listSlicesAlongX :: (Vector v a, Bin bX, Bin bY) => Histogram v (Bin2D bX bY) a -> [(BinValue bY, Histogram v bX a)]
    """  #539 (line in Coconut source)
    return [  #540 (line in Coconut source)
        (fromIndex(T.cast(T.Any, h.bins.binY), i), sliceAlongX(h, Index(i)))  #541 (line in Coconut source)
        for i in range(nBins2D(h.bins)[1])]  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSlicesAlongX)  #534 (line in Coconut source)


_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_Y_3 = _coconut.typing.TypeVar("_coconut_typevar_Y_3", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #546 (line in Coconut source)

def listSlicesAlongY(  #546 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_3, _coconut_typevar_Y_3], _coconut_typevar_A_36]  #547 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Any, Histogram[_coconut_typevar_Y_3, _coconut_typevar_A_36]])]:  #548 (line in Coconut source)
    """
    listSlicesAlongY :: (Vector v a, Bin bX, Bin bY) => Histogram v (Bin2D bX bY) a -> [(BinValue bX, Histogram v bY a)]
    """  #551 (line in Coconut source)
    return [  #552 (line in Coconut source)
        (fromIndex(T.cast(T.Any, h.bins.binX), i), sliceAlongY(h, Index(i)))  #553 (line in Coconut source)
        for i in range(nBins2D(h.bins)[0])]  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSlicesAlongY)  #546 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_Y_4 = _coconut.typing.TypeVar("_coconut_typevar_Y_4", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #558 (line in Coconut source)
_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #558 (line in Coconut source)

def breduceX(  #558 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, Histogram[_coconut_typevar_X_4, _coconut_typevar_A_37]], _coconut_typevar_C_9],  #559 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_4, _coconut_typevar_Y_4], _coconut_typevar_A_37]  #560 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_Y_4, _coconut_typevar_C_9]:  #561 (line in Coconut source)
    """
    breduceX :: (Vector v a, Vector v b, Bin bX, Bin bY) => (BinValue bY -> Histogram v bX a -> b) -> Histogram v (Bin2D bX bY) a -> Histogram v bY b
    """  #564 (line in Coconut source)
    return Histogram(h.bins.binY, nothing, tuple((f(y, k) for y, k in listSlicesAlongX(h))))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breduceX)  #558 (line in Coconut source)


_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #568 (line in Coconut source)
_coconut_typevar_Y_5 = _coconut.typing.TypeVar("_coconut_typevar_Y_5", infer_variance=True)  #568 (line in Coconut source)
_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #568 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #568 (line in Coconut source)

def breduceY(  #568 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, Histogram[_coconut_typevar_Y_5, _coconut_typevar_A_38]], _coconut_typevar_C_10],  #569 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_5, _coconut_typevar_Y_5], _coconut_typevar_A_38]  #570 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_X_5, _coconut_typevar_C_10]:  #571 (line in Coconut source)
    """
    breduceY :: (Vector v a, Vector v b, Bin bX, Bin bY) => (BinValue bX -> Histogram v bY a -> b) -> Histogram v (Bin2D bX bY) a -> Histogram v bX b
    """  #574 (line in Coconut source)
    return Histogram(h.bins.binX, nothing, tuple((f(x, k) for x, k in listSlicesAlongY(h))))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breduceY)  #568 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #578 (line in Coconut source)
_coconut_typevar_Y_6 = _coconut.typing.TypeVar("_coconut_typevar_Y_6", infer_variance=True)  #578 (line in Coconut source)
_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #578 (line in Coconut source)
_coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def reduceX(  #578 (line in Coconut source)
    f: _coconut.typing.Callable[[Histogram[_coconut_typevar_X_6, _coconut_typevar_A_39]], _coconut_typevar_C_11],  #579 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_6, _coconut_typevar_Y_6], _coconut_typevar_A_39]  #580 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_Y_6, _coconut_typevar_C_11]:  #581 (line in Coconut source)
    """
    reduceX :: (Vector v a, Vector v b, Bin bX, Bin bY) => (Histogram v bX a -> b) -> Histogram v (Bin2D bX bY) a -> Histogram v bY b
    -- a value for each slice along the x axis
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(breduceX)(lambda _, k: f(k), h)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reduceX)  #578 (line in Coconut source)


_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_Y_7 = _coconut.typing.TypeVar("_coconut_typevar_Y_7", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_C_12 = _coconut.typing.TypeVar("_coconut_typevar_C_12", infer_variance=True)  #589 (line in Coconut source)

@_coconut_tco  #595 (line in Coconut source)
def reduceY(  #589 (line in Coconut source)
    f: _coconut.typing.Callable[[Histogram[_coconut_typevar_Y_7, _coconut_typevar_A_40]], _coconut_typevar_C_12],  #590 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_7, _coconut_typevar_Y_7], _coconut_typevar_A_40]  #591 (line in Coconut source)
    ) -> Histogram[_coconut_typevar_X_7, _coconut_typevar_C_12]:  #592 (line in Coconut source)
    """
    reduceY :: (Vector v a, Vector v b, Bin bX, Bin bY) => (Histogram v bY a -> b) -> Histogram v (Bin2D bX bY) a -> Histogram v bX b
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(breduceY)(lambda _, k: f(k), h)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reduceY)  #589 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def _all_changed(  #599 (line in Coconut source)
    name: str,  #600 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], Histogram[T.Any, T.Any]],  #601 (line in Coconut source)
    slices: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Sequence[Histogram[T.Any, T.Any]]:  #602 (line in Coconut source)
    """What the slices become, which must have the same bins."""  #604 (line in Coconut source)
    _coconut_where_found_4 = [f(k) for _, k in slices]  #611 (line in Coconut source)


    if not _coconut_where_found_4:  #606 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: there are no slices")  #606 (line in Coconut source)
    if any((not binEq(k.bins, _coconut_where_found_4[0].bins) for k in _coconut_where_found_4)):  #608 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: slices with different bins")  #607 (line in Coconut source)
    return _coconut_where_found_4  #608 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_changed)  #599 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_Y_8 = _coconut.typing.TypeVar("_coconut_typevar_Y_8", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_Z_0 = _coconut.typing.TypeVar("_coconut_typevar_Z_0", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_C_13 = _coconut.typing.TypeVar("_coconut_typevar_C_13", infer_variance=True)  #614 (line in Coconut source)

def liftX(  #614 (line in Coconut source)
    f: _coconut.typing.Callable[[Histogram[_coconut_typevar_X_8, _coconut_typevar_A_41]], Histogram[_coconut_typevar_Z_0, _coconut_typevar_C_13]],  #615 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_8, _coconut_typevar_Y_8], _coconut_typevar_A_41]  #616 (line in Coconut source)
    ) -> Histogram[Bin2D[_coconut_typevar_Z_0, _coconut_typevar_Y_8], _coconut_typevar_C_13]:  #617 (line in Coconut source)
    """
    liftX :: (Bin bX, Bin bY, Bin bX', BinEq bX', Vector v a, Vector v b) => (Histogram v bX a -> Histogram v bX' b) -> Histogram v (Bin2D bX bY) a -> Histogram v (Bin2D bX' bY) b
    -- changes each slice along the x axis
    """  #621 (line in Coconut source)
    _coconut_where_found_5 = _all_changed("liftX", f, listSlicesAlongX(h))  #627 (line in Coconut source)


    return Histogram(  #622 (line in Coconut source)
        Bin2D(_coconut_where_found_5[0].bins, h.bins.binY),  #623 (line in Coconut source)
        nothing,  #624 (line in Coconut source)
        tuple((x for k in _coconut_where_found_5 for x in k.histData)))  #625 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftX)  #614 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_Y_9 = _coconut.typing.TypeVar("_coconut_typevar_Y_9", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_Z_1 = _coconut.typing.TypeVar("_coconut_typevar_Z_1", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_C_14 = _coconut.typing.TypeVar("_coconut_typevar_C_14", infer_variance=True)  #630 (line in Coconut source)

def liftY(  #630 (line in Coconut source)
    f: _coconut.typing.Callable[[Histogram[_coconut_typevar_Y_9, _coconut_typevar_A_42]], Histogram[_coconut_typevar_Z_1, _coconut_typevar_C_14]],  #631 (line in Coconut source)
    h: Histogram[Bin2D[_coconut_typevar_X_9, _coconut_typevar_Y_9], _coconut_typevar_A_42]  #632 (line in Coconut source)
    ) -> Histogram[Bin2D[_coconut_typevar_X_9, _coconut_typevar_Z_1], _coconut_typevar_C_14]:  #633 (line in Coconut source)
    """
    liftY :: (Bin bX, Bin bY, Bin bY', BinEq bY', Vector v a, Vector v b) => (Histogram v bY a -> Histogram v bY' b) -> Histogram v (Bin2D bX bY) a -> Histogram v (Bin2D bX bY') b
    """  #636 (line in Coconut source)
    _coconut_where_found_6 = _all_changed("liftY", f, listSlicesAlongY(h))  #642 (line in Coconut source)


    return Histogram(  #637 (line in Coconut source)
        Bin2D(h.bins.binX, _coconut_where_found_6[0].bins),  #638 (line in Coconut source)
        nothing,  #639 (line in Coconut source)
        tuple((x for row in _builtins.zip(*(k.histData for k in _coconut_where_found_6)) for x in row)))  #640 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftY)  #630 (line in Coconut source)


__all__ = [  #645 (line in Coconut source)
    # (Data.Histogram can't have the class Bin, since it has a module of that name)
    *(name for name in _Bin.__all__ if name != "Bin"),  #647 (line in Coconut source)
    "Histogram",  #648 (line in Coconut source)
    "histogram",  #649 (line in Coconut source)
    "histogramUO",  #650 (line in Coconut source)
    "asList",  #651 (line in Coconut source)
    "asVector",  #652 (line in Coconut source)
    "readHistogram",  #653 (line in Coconut source)
    "readFileHistogram",  #654 (line in Coconut source)
    "bins",  #655 (line in Coconut source)
    "histData",  #656 (line in Coconut source)
    "underflows",  #657 (line in Coconut source)
    "overflows",  #658 (line in Coconut source)
    "outOfRange",  #659 (line in Coconut source)
    "HistIndex",  #660 (line in Coconut source)
    "Index",  #661 (line in Coconut source)
    "Value",  #662 (line in Coconut source)
    "First",  #663 (line in Coconut source)
    "Last",  #664 (line in Coconut source)
    "histIndex",  #665 (line in Coconut source)
    "at",  #666 (line in Coconut source)
    "atV",  #667 (line in Coconut source)
    "atI",  #668 (line in Coconut source)
    "map",  #669 (line in Coconut source)
    "bmap",  #670 (line in Coconut source)
    "mapData",  #671 (line in Coconut source)
    "zip",  #672 (line in Coconut source)
    "zipSafe",  #673 (line in Coconut source)
    "convert",  #674 (line in Coconut source)
    "convertBinning",  #675 (line in Coconut source)
    "foldl",  #676 (line in Coconut source)
    "bfoldl",  #677 (line in Coconut source)
    "sum",  #678 (line in Coconut source)
    "minimum",  #679 (line in Coconut source)
    "minimumBy",  #680 (line in Coconut source)
    "maximum",  #681 (line in Coconut source)
    "maximumBy",  #682 (line in Coconut source)
    "minIndex",  #683 (line in Coconut source)
    "minIndexBy",  #684 (line in Coconut source)
    "maxIndex",  #685 (line in Coconut source)
    "maxIndexBy",  #686 (line in Coconut source)
    "minBin",  #687 (line in Coconut source)
    "minBinBy",  #688 (line in Coconut source)
    "maxBin",  #689 (line in Coconut source)
    "maxBinBy",  #690 (line in Coconut source)
    "slice",  #691 (line in Coconut source)
    "rebin",  #692 (line in Coconut source)
    "rebinFold",  #693 (line in Coconut source)
    "sliceAlongX",  #694 (line in Coconut source)
    "sliceAlongY",  #695 (line in Coconut source)
    "listSlicesAlongX",  #696 (line in Coconut source)
    "listSlicesAlongY",  #697 (line in Coconut source)
    "reduceX",  #698 (line in Coconut source)
    "breduceX",  #699 (line in Coconut source)
    "reduceY",  #700 (line in Coconut source)
    "breduceY",  #701 (line in Coconut source)
    "liftX",  #702 (line in Coconut source)
    "liftY"]  #703 (line in Coconut source)
