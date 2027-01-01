#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8acaf0b0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/DocTest/Example.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DocTest.Example: comparing what an example prints with what its documentation says
(doctest's Runner.Example).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Char import isPrint  #10 (line in Coconut source)
from prelude.Test.DocTest.Parse import Chunks  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import ExpectedLine  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import ExpectedResult  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import LineChunk  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import PlainChunk  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import WildCardChunk  #11 (line in Coconut source)
from prelude.Test.DocTest.Parse import WildCardLine  #11 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #22 (line in Coconut source)
    """
    data Result = Equal | NotEqual [String]
    -- (with a message's lines)
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Equal], _coconut.typing.Type[NotEqual]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Equal', 'NotEqual')  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #22 (line in Coconut source)
class Equal(_coconut_union_Result, _coconut.collections.namedtuple("Equal", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class NotEqual(_coconut_union_Result, _coconut.NamedTuple("NotEqual", [("message", 'T.List[str]')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('message',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        message: T.List[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #28 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = Equal | NotEqual  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Equal, NotEqual)  #22 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #22 (line in Coconut source)
    Result = _coconut_union_Result  #22 (line in Coconut source)

class _Chunks(_coconut.NamedTuple("_Chunks", [("matched", 'str'), ("expanded", 'str')])):  #31 (line in Coconut source)
    """How far a line matched: what of it is in the example, and with .s for its wildcards."""  #32 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('matched', 'expanded')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        matched: str  #31 (line in Coconut source)
        expanded: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matched, expanded,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matched', 'expanded'))  #31 (line in Coconut source)

class _Lines(_coconut.NamedTuple("_Lines", [("line", 'int'), ("partial", 'str')])):  #35 (line in Coconut source)
    """How far an output matched: the line where it stopped, and how much of that did."""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('line', 'partial')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        line: int  #35 (line in Coconut source)
        partial: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, partial,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'partial'))  #35 (line in Coconut source)

def _best(key: _coconut.typing.Callable[[T.Any], T.Any], matches: _coconut.typing.Iterable[T.Any]) -> T.Any:  #39 (line in Coconut source)
    """The longest match (nothing is a complete one), or the first of several."""  #40 (line in Coconut source)
    return max(matches, key=lambda match: (1, ()) if match == nothing else (0, key(match.x)))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #39 (line in Coconut source)


def _common_prefix(xs: str, ys: str) -> str:  #44 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #45 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #45 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #45 (line in Coconut source)
                x = _coconut.unmatched  #45 (line in Coconut source)
                y = _coconut.unmatched  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #45 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #45 (line in Coconut source)
            if _coconut_match_kwargs:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            x = _coconut_match_set_name_x  #45 (line in Coconut source)
            y = _coconut_match_set_name_y  #45 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #45 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)
            return x == y  #45 (line in Coconut source)

    return "".join([x for x, _ in takewhile((((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(xs, ys))])  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_prefix)  #44 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _stopped(xs: str, ys: str) -> Maybe[_Chunks]:  #48 (line in Coconut source)
    common = _common_prefix(xs, ys)  #49 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_Chunks(common, common))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #48 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def _match_chunks(expected: _coconut.typing.Sequence[LineChunk], actual: str) -> Maybe[_Chunks]:  #53 (line in Coconut source)
        """Where a line stops matching, if it does."""  #53 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PlainChunk, 'PlainChunk', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PlainChunk, 'PlainChunk', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, WildCardChunk, 'WildCardChunk', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #56 (line in Coconut source)
        if _coconut.isinstance(expected, _coconut.abc.Sequence) and not _coconut.isinstance(expected, (_coconut.str, _coconut.bytes)) and _coconut.len(expected) == 0:  #56 (line in Coconut source)
            return Just(_Chunks("", "")) if actual else nothing  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #57 (line in Coconut source)
        if _coconut.isinstance(expected, _coconut.abc.Sequence) and not _coconut.isinstance(expected, (_coconut.str, _coconut.bytes)) and _coconut.len(expected) == 1 and _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_item_0 = expected[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, PlainChunk)  #57 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(PlainChunk)(_coconut_case_item_0))[0]  #57 (line in Coconut source)
            return (nothing if _coconut_case_text_0.rstrip() == actual.rstrip() else _stopped(_coconut_case_text_0, actual))  #58 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #60 (line in Coconut source)
        if _coconut.isinstance(expected, _coconut.abc.Sequence) and not _coconut.isinstance(expected, (_coconut.str, _coconut.bytes)) and _coconut.len(expected) >= 1 and _coconut.bool():  #60 (line in Coconut source)
            _coconut_case_item_1 = expected[0]  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, PlainChunk)  #60 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(PlainChunk)(_coconut_case_item_1))[0]  #60 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(expected)[1:]  #61 (line in Coconut source)
            return (_match_chunks(_coconut_case_rest_0, actual[len(_coconut_case_text_1):]).__fmap__(  #61 (line in Coconut source)
                    lambda found: _Chunks(_coconut_case_text_1 + found.matched, _coconut_case_text_1 + found.expanded))  #62 (line in Coconut source)
                if actual.startswith(_coconut_case_text_1)  #64 (line in Coconut source)
                else _stopped(_coconut_case_text_1, actual))  #65 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #67 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(WildCardChunk, _coconut.typing.cast(WildCardChunk, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #67 (line in Coconut source)
        if _coconut.isinstance(expected, _coconut.abc.Sequence) and not _coconut.isinstance(expected, (_coconut.str, _coconut.bytes)) and _coconut.len(expected) >= 1 and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_2 = expected[0]  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_0)  #67 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(expected)[1:]  #67 (line in Coconut source)
            return _best(  #67 (line in Coconut source)
                lambda found: len(found.matched), (*(  #68 (line in Coconut source)
                        _match_chunks(_coconut_case_rest_1, actual[skipped:]).__fmap__(_coconut_partial(_after_dots, skipped))  #71 (line in Coconut source)
                        for skipped in range(1, len(actual) + 1)),  #72 (line in Coconut source)
                    Just(_Chunks("", "." * len(actual))) if _coconut_case_rest_1 else nothing))  #74 (line in Coconut source)


        raise _coconut.NotImplementedError  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('1 expected, actual', {"expected": '_coconut.typing.Sequence[LineChunk]', "actual": 'str', "return": 'Maybe[_Chunks]'})  #53 (line in Coconut source)
    def _match_chunks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """Where a line stops matching, if it does."""  #53 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_sentinel  #53 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if not TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #56 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_3  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], actual)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    if actual:  #56 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(_Chunks("", ""))  #56 (line in Coconut source)
                    return nothing  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #57 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_5  #57 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, PlainChunk if TYPE_CHECKING or _coconut_type(PlainChunk) is _coconut_type else _coconut_checkable(PlainChunk)):  #57 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_6, PlainChunk, 'PlainChunk', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #57 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_1[0]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_0 = True  #57 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #57 (line in Coconut source)
                                _coconut_match_check_0 = None  #57 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, PlainChunk, 'PlainChunk', 1, ())  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    text = _coconut_match_set_name_text  #57 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #57 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([PlainChunk(text)], actual)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    if text.rstrip() == actual.rstrip():  #58 (line in Coconut source)
                        return nothing  #58 (line in Coconut source)
                    return _coconut_tail_call_of(_stopped)(text, actual)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #60 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #60 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_8  #60 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_9 or _coconut.isinstance(_coconut_match_temp_9, PlainChunk if TYPE_CHECKING or _coconut_type(PlainChunk) is _coconut_type else _coconut_checkable(PlainChunk))):  #60 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PlainChunk, 'PlainChunk', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #60 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_7)[1:]  #60 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #60 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_10[0]  #60 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_11  #60 (line in Coconut source)
                                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                    _coconut_match_check_0 = True  #60 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #60 (line in Coconut source)
                                _coconut_match_check_0 = None  #60 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_9, PlainChunk, 'PlainChunk', 1, ())  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    text = _coconut_match_set_name_text  #60 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #60 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #60 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #60 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([PlainChunk(text)] + rest, actual)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)

                    if actual.startswith(text):  #64 (line in Coconut source)
                        return _coconut_tail_call_of(_match_chunks(rest, actual[len(text):]).__fmap__)(  #61 (line in Coconut source)
                                lambda found: _Chunks(text + found.matched, text + found.expanded))  #62 (line in Coconut source)
                    return _coconut_tail_call_of(_stopped)(text, actual)  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #67 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #67 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) >= 1):  #67 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[0]  #67 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_13  #67 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, WildCardChunk if TYPE_CHECKING or _coconut_type(WildCardChunk) is _coconut_type else _coconut_checkable(WildCardChunk)):  #67 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, WildCardChunk, 'WildCardChunk', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut.list(_coconut_match_temp_12)[1:]  #67 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #67 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_16  #67 (line in Coconut source)
                                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                    _coconut_match_check_0 = True  #67 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #67 (line in Coconut source)
                                _coconut_match_check_0 = None  #67 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_14, WildCardChunk, 'WildCardChunk', 0, ())  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #67 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #67 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #67 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([WildCardChunk()] + rest, actual)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

                    return _coconut_tail_call_of(_best)(  #67 (line in Coconut source)
                        lambda found: len(found.matched), (*(  #68 (line in Coconut source)
                                _match_chunks(rest, actual[skipped:]).__fmap__(_coconut_partial(_after_dots, skipped))  #71 (line in Coconut source)
                                for skipped in range(1, len(actual) + 1)),  #72 (line in Coconut source)
                            Just(_Chunks("", "." * len(actual))) if rest else nothing))  #74 (line in Coconut source)



        if not _coconut_match_check_0:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_chunks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #53 (line in Coconut source)




def _after_dots(skipped: int, found: _Chunks) -> _Chunks:  #79 (line in Coconut source)
    return _Chunks(found.matched, "." * skipped + found.expanded)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_dots)  #79 (line in Coconut source)


def _further(lines: int, found: _Lines) -> _Lines:  #83 (line in Coconut source)
    return _Lines(  #83 (line in Coconut source)
        found.line + lines, found.partial)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_further)  #83 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _match_lines(expected: _coconut.typing.Sequence[ExpectedLine], actual: _coconut.typing.Sequence[str]) -> Maybe[_Lines]:  #88 (line in Coconut source)
        """Where an output stops matching, if it does."""  #88 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, WildCardLine, 'WildCardLine', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WildCardLine, 'WildCardLine', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #91 (line in Coconut source)
        _coconut_case_item_3 = expected  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((actual,)))  #91 (line in Coconut source)
        _coconut_case_item_4 = actual  #91 (line in Coconut source)
        if _coconut.bool():  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #91 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 0  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #91 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 0  #91 (line in Coconut source)
            return nothing  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #92 (line in Coconut source)
        _coconut_case_item_5 = expected  #92 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(WildCardLine, _coconut.typing.cast(WildCardLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((actual,)))  #92 (line in Coconut source)
        _coconut_case_item_6 = actual  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #92 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_1)  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 0  #92 (line in Coconut source)
            return nothing  #92 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #93 (line in Coconut source)
        _coconut_case_item_8 = expected  #93 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((actual,)))  #93 (line in Coconut source)
        _coconut_case_item_9 = actual  #93 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #93 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) >= 1  #93 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Chunks)  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #93 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) >= 1  #93 (line in Coconut source)
            chunks = _coconut.data_fields_tuple(_coconut.fields_of(Chunks)(_coconut_case_item_10))[0]  #93 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_8)[1:]  #93 (line in Coconut source)
            line = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
            lines = _coconut.list(_coconut_case_item_9)[1:]  #93 (line in Coconut source)
            _coconut_case_found_0 = _match_chunks(chunks, line)  #94 (line in Coconut source)
            return (  #95 (line in Coconut source)
                _match_lines(_coconut_case_rest_2, lines).__fmap__(_coconut_partial(_further, 1))  #96 (line in Coconut source)
                if _coconut_case_found_0 == nothing  #97 (line in Coconut source)
                else _coconut_case_found_0.__fmap__(lambda partial: _Lines(1, partial.expanded)))  #98 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((expected,)))  #100 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(WildCardLine, _coconut.typing.cast(WildCardLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.isinstance(expected, _coconut.abc.Sequence) and not _coconut.isinstance(expected, (_coconut.str, _coconut.bytes)) and _coconut.len(expected) >= 1 and _coconut.bool():  #100 (line in Coconut source)
            _coconut_case_item_11 = expected[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_11, _coconut_case_instance_2)  #100 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(expected)[1:]  #100 (line in Coconut source)
            return _best(  #100 (line in Coconut source)
                lambda found: (len(found.partial), found.line), (*(  #101 (line in Coconut source)
                        _match_lines(_coconut_case_rest_3, actual[skipped:]).__fmap__(_coconut_partial(_further, skipped))  #104 (line in Coconut source)
                        for skipped in range(len(actual))),  #105 (line in Coconut source)
                    Just(_Lines(len(actual) + 1, "")) if _coconut_case_rest_3 else nothing)  #107 (line in Coconut source)
                ) if actual else Just(_Lines(1, ""))  #109 (line in Coconut source)
        return Just(_Lines(1, ""))  #110 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('1 expected, actual', {"expected": '_coconut.typing.Sequence[ExpectedLine]', "actual": '_coconut.typing.Sequence[str]', "return": 'Maybe[_Lines]'})  #88 (line in Coconut source)
    def _match_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """Where an output stops matching, if it does."""  #88 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_sentinel  #88 (line in Coconut source)
        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if not TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 0) and ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 0):  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
                if _coconut_match_check_1:  #91 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                    return nothing  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #92 (line in Coconut source)
                if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 1) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 0):  #92 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_20[0]  #92 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, WildCardLine if TYPE_CHECKING or _coconut_type(WildCardLine) is _coconut_type else _coconut_checkable(WildCardLine)):  #92 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_22, WildCardLine, 'WildCardLine', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #92 (line in Coconut source)
                                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                    _coconut_match_check_1 = True  #92 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #92 (line in Coconut source)
                                _coconut_match_check_1 = None  #92 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_22, WildCardLine, 'WildCardLine', 0, ())  #92 (line in Coconut source)
                if _coconut_match_check_1:  #92 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #92 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([WildCardLine()], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)

                    return nothing  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) >= 1) and ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) >= 1):  #93 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_24[0]  #93 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, Chunks if TYPE_CHECKING or _coconut_type(Chunks) is _coconut_type else _coconut_checkable(Chunks)):  #93 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_23)[1:]  #93 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.list(_coconut_match_temp_24)[1:]  #93 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #93 (line in Coconut source)
                                _coconut_match_set_name_chunks = _coconut_match_temp_26[0]  #93 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_27  #93 (line in Coconut source)
                                _coconut_match_set_name_lines = _coconut_match_temp_28  #93 (line in Coconut source)
                                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                    _coconut_match_check_1 = True  #93 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #93 (line in Coconut source)
                                _coconut_match_check_1 = None  #93 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_25, Chunks, 'Chunks', 1, ())  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #93 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #93 (line in Coconut source)
                    line = _coconut_match_set_name_line  #93 (line in Coconut source)
                    lines = _coconut_match_set_name_lines  #93 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #93 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Chunks(chunks)] + rest, [line] + lines)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)

                    found = _match_chunks(chunks, line)  #94 (line in Coconut source)
                    if found == nothing:  #97 (line in Coconut source)
                        return _coconut_tail_call_of(_match_lines(rest, lines).__fmap__)(_coconut_partial(_further, 1))  #96 (line in Coconut source)
                    return _coconut_tail_call_of(found.__fmap__)(lambda partial: _Lines(1, partial.expanded))  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("actual" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actual")  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #100 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29[0]  #100 (line in Coconut source)
                    _coconut_match_set_name_actual = _coconut_match_temp_30  #100 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_31 or _coconut.isinstance(_coconut_match_temp_31, WildCardLine if TYPE_CHECKING or _coconut_type(WildCardLine) is _coconut_type else _coconut_checkable(WildCardLine))):  #100 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, WildCardLine, 'WildCardLine', 0) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #100 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_temp_29)[1:]  #100 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_33  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #100 (line in Coconut source)
                            _coconut_match_check_1 = None  #100 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_31, WildCardLine, 'WildCardLine', 0, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #100 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #100 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([WildCardLine()] + rest, actual)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                if actual:  #109 (line in Coconut source)
                    return _coconut_tail_call_of(_best)(  #100 (line in Coconut source)
                        lambda found: (len(found.partial), found.line), (*(  #101 (line in Coconut source)
                                _match_lines(rest, actual[skipped:]).__fmap__(_coconut_partial(_further, skipped))  #104 (line in Coconut source)
                                for skipped in range(len(actual))),  #105 (line in Coconut source)
                            Just(_Lines(len(actual) + 1, "")) if rest else nothing))  #107 (line in Coconut source)
                return _coconut_tail_call_of(Just)(_Lines(1, ""))  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_Lines(1, ""))  #110 (line in Coconut source)



        if not _coconut_match_check_1:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _match_lines', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #88 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    def _chunk_text(chunk: LineChunk) -> str:  #113 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #113 (line in Coconut source)
            if _coconut.isinstance(chunk, _coconut.unhandled_data_type(PlainChunk, 1)[0] or PlainChunk) or _coconut.isinstance(chunk, _coconut.unhandled_data_type(WildCardChunk, 0)[0] or WildCardChunk):  #113 (line in Coconut source)
                pass  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #113 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, PlainChunk, 'PlainChunk', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, WildCardChunk, 'WildCardChunk', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut.isinstance(chunk, PlainChunk):  #115 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(PlainChunk)(chunk))[0]  #115 (line in Coconut source)
            return text  #115 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(WildCardChunk, _coconut.typing.cast(WildCardChunk, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #116 (line in Coconut source)
        if _coconut.is_instance(chunk, _coconut_case_instance_3):  #116 (line in Coconut source)
            return "..."  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'LineChunk', "return": 'str'})  #113 (line in Coconut source)
    def _chunk_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_2:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, PlainChunk if TYPE_CHECKING or _coconut_type(PlainChunk) is _coconut_type else _coconut_checkable(PlainChunk)):  #115 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, PlainChunk, 'PlainChunk', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_35[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #115 (line in Coconut source)
                        _coconut_match_check_2 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, PlainChunk, 'PlainChunk', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                text = _coconut_match_set_name_text  #115 (line in Coconut source)

                return text  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, WildCardChunk if TYPE_CHECKING or _coconut_type(WildCardChunk) is _coconut_type else _coconut_checkable(WildCardChunk)):  #116 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, WildCardChunk, 'WildCardChunk', 0)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #116 (line in Coconut source)
                        _coconut_match_check_2 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, WildCardChunk, 'WildCardChunk', 0, ())  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)

                return "..."  #116 (line in Coconut source)



        if not _coconut_match_check_2:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chunk_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #113 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    def _line_text(line: ExpectedLine) -> str:  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(Chunks, 1)[0] or Chunks) or _coconut.isinstance(line, _coconut.unhandled_data_type(WildCardLine, 0)[0] or WildCardLine):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(line)  #119 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, WildCardLine, 'WildCardLine', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(line, Chunks):  #121 (line in Coconut source)
            chunks = _coconut.data_fields_tuple(_coconut.fields_of(Chunks)(line))[0]  #121 (line in Coconut source)
            return "".join(map(_chunk_text, chunks))  #121 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(WildCardLine, _coconut.typing.cast(WildCardLine, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(line, _coconut_case_instance_4):  #122 (line in Coconut source)
            return "..."  #122 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_match_params('1 line', {"line": 'ExpectedLine', "return": 'str'})  #119 (line in Coconut source)
    def _line_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Chunks if TYPE_CHECKING or _coconut_type(Chunks) is _coconut_type else _coconut_checkable(Chunks)):  #121 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_39[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_3 = True  #121 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #121 (line in Coconut source)
                        _coconut_match_check_3 = None  #121 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, Chunks, 'Chunks', 1, ())  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #121 (line in Coconut source)

                return "".join(map(_chunk_text, chunks))  #121 (line in Coconut source)

        if not _coconut_match_check_3:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, WildCardLine if TYPE_CHECKING or _coconut_type(WildCardLine) is _coconut_type else _coconut_checkable(WildCardLine)):  #122 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, WildCardLine, 'WildCardLine', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_3 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #122 (line in Coconut source)
                        _coconut_match_check_3 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_40, WildCardLine, 'WildCardLine', 0, ())  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)

                return "..."  #122 (line in Coconut source)



        if not _coconut_match_check_3:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #119 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _escaped_line(func: _coconut.typing.Callable[[str], str], line: ExpectedLine) -> ExpectedLine:  #125 (line in Coconut source)
        """A line with a function used on its text."""  #125 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        if _coconut.isinstance(line, Chunks):  #128 (line in Coconut source)
            chunks = _coconut.data_fields_tuple(_coconut.fields_of(Chunks)(line))[0]  #128 (line in Coconut source)
            return Chunks(  #128 (line in Coconut source)
                [PlainChunk(func(c.text)) if (isinstance)(c, PlainChunk) else c for c in chunks])  #129 (line in Coconut source)
        return line  #131 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 func, line', {"func": '_coconut.typing.Callable[[str], str]', "line": 'ExpectedLine', "return": 'ExpectedLine'})  #125 (line in Coconut source)
    def _escaped_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """A line with a function used on its text."""  #125 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_4:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Chunks if TYPE_CHECKING or _coconut_type(Chunks) is _coconut_type else _coconut_checkable(Chunks)):  #128 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Chunks, 'Chunks', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_43[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_4 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #128 (line in Coconut source)
                        _coconut_match_check_4 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_42, Chunks, 'Chunks', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_4:  #128 (line in Coconut source)
                func = _coconut_match_set_name_func  #128 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #128 (line in Coconut source)

                return _coconut_tail_call_of(Chunks)(  #128 (line in Coconut source)
                    [PlainChunk(func(c.text)) if (isinstance)(c, PlainChunk) else c for c in chunks])  #129 (line in Coconut source)

        if not _coconut_match_check_4:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #131 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_44  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_4 = True  #131 (line in Coconut source)
            if _coconut_match_check_4:  #131 (line in Coconut source)
                line = _coconut_match_set_name_line  #131 (line in Coconut source)

                return line  #131 (line in Coconut source)



        if not _coconut_match_check_4:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escaped_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #125 (line in Coconut source)




def _is_safe(c: str) -> bool:  #134 (line in Coconut source)
    return c == " " or (isPrint(c) and not c.isspace())  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_safe)  #134 (line in Coconut source)


def mkResult(expected: ExpectedResult, actual: _coconut.typing.Sequence[str]) -> Result:  #137 (line in Coconut source)
    """
    mkResult :: ExpectedResult -> [String] -> Result
    -- compares an output, as its lines. If any of it can't be seen, all of it is escaped
    """  #141 (line in Coconut source)
    all_text = "".join([*map(_line_text, expected), *actual])  #142 (line in Coconut source)
    escape = ident if all(map(_is_safe, all_text)) else lambda text: show(text.rstrip())[1:-1]  #143 (line in Coconut source)
    shown = [_escaped_line(escape, line) for line in expected]  #144 (line in Coconut source)
    lines = [escape(line) for line in actual]  #145 (line in Coconut source)
    _coconut_case_match_to_0 = _match_lines(shown, lines)  #146 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #147 (line in Coconut source)
        found = _coconut.unmatched  #147 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #147 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #147 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_45[0]  #147 (line in Coconut source)
            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
    if _coconut_case_match_check_0:  #147 (line in Coconut source)
        found = _coconut_match_set_name_found  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
        return NotEqual(_message(shown, lines, found))  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        return Equal()  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkResult)  #137 (line in Coconut source)


def _message(expected: _coconut.typing.Sequence[ExpectedLine], actual: _coconut.typing.Sequence[str], found: _Lines) -> T.List[str]:  #153 (line in Coconut source)
    has_wildcard = any(("..." in _line_text(line) for line in expected))  #154 (line in Coconut source)
    marker = (  #155 (line in Coconut source)
        found.partial  #156 (line in Coconut source)
        if has_wildcard and len(found.partial) > 30  #157 (line in Coconut source)
        else " " * len(found.partial)  #158 (line in Coconut source)
        ) + "^"  #159 (line in Coconut source)
    return [  #160 (line in Coconut source)
        *_labelled("expected: ", [_line_text(line) for line in expected]),  #161 (line in Coconut source)
        *_labelled(" but got: ", [*actual[:found.line], marker, *actual[found.line:]])]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #153 (line in Coconut source)


def _labelled(label: str, lines: _coconut.typing.Sequence[str]) -> T.List[str]:  #166 (line in Coconut source)
    return [  #167 (line in Coconut source)
        label + line if i == 0 else " " * len(label) + line  #168 (line in Coconut source)
        for i, line in enumerate(lines or ["",])]  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labelled)  #166 (line in Coconut source)


__all__ = ["Result", "Equal", "NotEqual", "mkResult"]  #173 (line in Coconut source)
