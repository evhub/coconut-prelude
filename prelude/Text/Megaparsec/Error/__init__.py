#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf735448d

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Error/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Error: parse errors, and how they're shown. str(bundle)
gives the message that's meant for people (errorBundlePretty):

    settings.conf:3:9:
      |
    3 | port = 80a
      |         ^
    unexpected 'a'
    expecting digit or end of line
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import overloaded  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.base.types import LT  #16 (line in Coconut source)
from prelude.base.types import EQ  #16 (line in Coconut source)
from prelude.base.types import GT  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #18 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import Pos  #18 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import sourcePosPretty  #18 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #19 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import showTokens  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import tokensLength  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _source  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _pos_state  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _moves  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Stream import _line_at  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import stringLength  #28 (line in Coconut source)


class _coconut_union_ErrorItem(_coconut.union_base):  #31 (line in Coconut source)
    """
    data ErrorItem t = Tokens (NonEmpty t) | Label (NonEmpty Char) | EndOfInput
    -- something that was found or expected; the tokens are a str or bytes if
    --  that's what was being parsed, and otherwise a tuple
    """  #36 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Tokens], _coconut.typing.Type[Label], _coconut.typing.Type[EndOfInput]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorItem]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Tokens', 'Label', 'EndOfInput')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ErrorItem'))(_coconut_union_ErrorItem)  #31 (line in Coconut source)
class Tokens(_coconut_union_ErrorItem, _coconut.typing.NamedTuple("Tokens", [("tokens", 'T.Any')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('tokens',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        tokens: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tokens,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tokens',))  #37 (line in Coconut source)
class Label(_coconut_union_ErrorItem, _coconut.typing.NamedTuple("Label", [("label", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('label',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        label: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #38 (line in Coconut source)
class EndOfInput(_coconut_union_ErrorItem, _coconut.collections.namedtuple("EndOfInput", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    ErrorItem = Tokens | Label | EndOfInput  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_ErrorItem.__union_variants__ = (Tokens, Label, EndOfInput)  #31 (line in Coconut source)
    _coconut_union_ErrorItem.__union__ = _coconut_union_ErrorItem  #31 (line in Coconut source)
    ErrorItem = _coconut_union_ErrorItem  #31 (line in Coconut source)

class _coconut_union_ErrorFancy(_coconut.union_base):  #42 (line in Coconut source)
    """
    data ErrorFancy e = ErrorFail String                     -- fail was used
                      | ErrorIndentation Ordering Pos Pos    -- how it should compare, to what, and what it was
                      | ErrorCustom e
    """  #47 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ErrorFail], _coconut.typing.Type[ErrorIndentation], _coconut.typing.Type[ErrorCustom]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorFancy]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('ErrorFail', 'ErrorIndentation', 'ErrorCustom')  #42 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ErrorFancy'))(_coconut_union_ErrorFancy)  #42 (line in Coconut source)
class ErrorFail(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorFail", [("message", 'str')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('message',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        message: str  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #48 (line in Coconut source)
class ErrorIndentation(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorIndentation", [("ordering", 'Ordering'), ("reference", 'Pos'), ("actual", 'Pos')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('ordering', 'reference', 'actual')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        ordering: Ordering  #49 (line in Coconut source)
        reference: Pos  #49 (line in Coconut source)
        actual: Pos  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ordering, reference, actual,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ordering', 'reference', 'actual'))  #49 (line in Coconut source)
class ErrorCustom(_coconut_union_ErrorFancy, _coconut.typing.NamedTuple("ErrorCustom", [("error", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('error',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        error: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #50 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    ErrorFancy = ErrorFail | ErrorIndentation | ErrorCustom  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_ErrorFancy.__union_variants__ = (ErrorFail, ErrorIndentation, ErrorCustom)  #42 (line in Coconut source)
    _coconut_union_ErrorFancy.__union__ = _coconut_union_ErrorFancy  #42 (line in Coconut source)
    ErrorFancy = _coconut_union_ErrorFancy  #42 (line in Coconut source)

class _coconut_union_ParseError(_coconut.union_base):  #53 (line in Coconut source)
    """
    data ParseError s e = TrivialError Int (Maybe (ErrorItem (Token s))) (Set (ErrorItem (Token s)))
                        | FancyError Int (Set (ErrorFancy e))
    -- an error at some offset in the input: what was unexpected and
    --  everything that was expected, or one that the parser itself reported
    """  #59 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TrivialError], _coconut.typing.Type[FancyError]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParseError]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('TrivialError', 'FancyError')  #53 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def __mappend__(self: ParseError, other: ParseError) -> ParseError:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(self, other)  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __mempty__() -> ParseError:  #71 (line in Coconut source)
        return TrivialError(0, nothing, _coconut.frozenset())  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __str__(self: ParseError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call_of(parseErrorPretty)(self)  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ParseError'))(_coconut_union_ParseError)  #53 (line in Coconut source)
class TrivialError(_coconut_union_ParseError, _coconut.typing.NamedTuple("TrivialError", [("offset", 'int'), ("unexpected", 'Maybe[ErrorItem]'), ("expected", 'T.FrozenSet[ErrorItem]')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('offset', 'unexpected', 'expected')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        offset: int  #60 (line in Coconut source)
        unexpected: Maybe[ErrorItem]  #60 (line in Coconut source)
        expected: T.FrozenSet[ErrorItem]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, unexpected, expected,) = _coconut.data_field_getters(3)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'unexpected', 'expected'))  #60 (line in Coconut source)
class FancyError(_coconut_union_ParseError, _coconut.typing.NamedTuple("FancyError", [("offset", 'int'), ("errors", 'T.FrozenSet[ErrorFancy]')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('offset', 'errors')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        offset: int  #65 (line in Coconut source)
        errors: T.FrozenSet[ErrorFancy]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, errors,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'errors'))  #65 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    ParseError = TrivialError | FancyError  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_ParseError.__union_variants__ = (TrivialError, FancyError)  #53 (line in Coconut source)
    _coconut_union_ParseError.__union__ = _coconut_union_ParseError  #53 (line in Coconut source)
    ParseError = _coconut_union_ParseError  #53 (line in Coconut source)

class ParseErrorBundle(_coconut.typing.NamedTuple("ParseErrorBundle", [("bundleErrors", 'NonEmpty[ParseError]'), ("bundlePosState", 'PosState')])):  #76 (line in Coconut source)
    """
    data ParseErrorBundle s e = ParseErrorBundle {bundleErrors :: NonEmpty (ParseError s e),
                                                  bundlePosState :: PosState s}
    -- errors in the order of their offsets, with what it takes to show them
    """  #81 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('bundleErrors', 'bundlePosState')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        bundleErrors: NonEmpty[ParseError]  #76 (line in Coconut source)
        bundlePosState: PosState  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bundleErrors, bundlePosState,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def __str__(self) -> str:  #82 (line in Coconut source)
        return _coconut_tail_call_of(errorBundlePretty)(self)  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bundleErrors', 'bundlePosState'))  #82 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    def mapParseError(func: _coconut.typing.Callable[[T.Any], T.Any], err: ParseError) -> ParseError:  #85 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #85 (line in Coconut source)

        if _coconut.isinstance(err, FancyError):  #91 (line in Coconut source)
            offset = err.offset  #91 (line in Coconut source)
            errors = err.errors  #91 (line in Coconut source)
            return FancyError(  #91 (line in Coconut source)
                offset,  #92 (line in Coconut source)
                frozenset(  #93 (line in Coconut source)
                    (ErrorCustom(func(e.error)) if (isinstance)(e, ErrorCustom) else e  #94 (line in Coconut source)
                    for e in errors)))  #95 (line in Coconut source)
        return err  #98 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_match_params('0 func, err', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "err": 'ParseError', "return": 'ParseError'})  #85 (line in Coconut source)
    def mapParseError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FancyError):  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FancyError and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FancyError, 'FancyError', 2)  #91 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_1[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_1[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                func = _coconut_match_set_name_func  #91 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #91 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #91 (line in Coconut source)

                return FancyError(  #91 (line in Coconut source)
                    offset,  #92 (line in Coconut source)
                    frozenset(  #93 (line in Coconut source)
                        (ErrorCustom(func(e.error)) if (isinstance)(e, ErrorCustom) else e  #94 (line in Coconut source)
                        for e in errors)))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #98 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                err = _coconut_match_set_name_err  #98 (line in Coconut source)

                return err  #98 (line in Coconut source)



        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapParseError', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




errorOffset = ((lambda _coconut_obj: _coconut_obj.offset) if TYPE_CHECKING else _coconut.operator.attrgetter("offset"))  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def setErrorOffset(offset: int, err: ParseError) -> ParseError:  #104 (line in Coconut source)
    """
    setErrorOffset :: Int -> ParseError s e -> ParseError s e
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(offset=offset)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorOffset)  #104 (line in Coconut source)


def _item_key(item: ErrorItem) -> T.Any:  #111 (line in Coconut source)
    _coconut_case_match_to_0 = item  #112 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #113 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #113 (line in Coconut source)
        toks = _coconut_sentinel  #113 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Tokens):  #113 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Tokens and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Tokens, 'Tokens', 1)  #113 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #113 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_3[0]  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
    if _coconut_case_match_check_0:  #113 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
        return (0, toks if (isinstance)(toks, (str, bytes)) else str(toks))  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_sentinel  #115 (line in Coconut source)
            label = _coconut_sentinel  #115 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Label):  #115 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Label and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Label, 'Label', 1)  #115 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #115 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_4[0]  #115 (line in Coconut source)
                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
        if _coconut_case_match_check_0:  #115 (line in Coconut source)
            label = _coconut_match_set_name_label  #115 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
            return (1, label)  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #117 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is EndOfInput and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, EndOfInput, 'EndOfInput', 0)  #117 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #117 (line in Coconut source)
                _coconut_case_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
            return (2, "")  #118 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Tokens) or _coconut.isinstance(_coconut_case_match_to_0, Label) or _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #112 (line in Coconut source)
                _coconut.match_already_handled()  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #112 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #112 (line in Coconut source)
            try: assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #112 (line in Coconut source)
            finally: pass  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_key)  #111 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _latest(x: Maybe[ErrorItem], y: Maybe[ErrorItem]) -> Maybe[ErrorItem]:  #121 (line in Coconut source)
        """The greater of two unexpected items."""  #121 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #121 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #121 (line in Coconut source)
                _coconut.match_unhandled(x)  #121 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #121 (line in Coconut source)
                    pass  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_unhandled(x)  #121 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #121 (line in Coconut source)
                    pass  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #121 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #124 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Just)(x)[0]  #124 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(y)[0]  #124 (line in Coconut source)
            return Just(max(_coconut_case_y_0, _coconut_case_x_0, key=_item_key))  #124 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #125 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #125 (line in Coconut source)
            return _coconut_case_y_1  #125 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #126 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #126 (line in Coconut source)
            return _coconut_case_x_1  #126 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[ErrorItem]', "y": 'Maybe[ErrorItem]', "return": 'Maybe[ErrorItem]'})  #121 (line in Coconut source)
    def _latest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """The greater of two unexpected items."""  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #124 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Just)) and (_coconut.isinstance(_coconut_match_temp_7, Just)):  #124 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                y = _coconut_match_set_name_y  #124 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(y, x, key=_item_key))  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing):  #125 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #125 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                y = _coconut_match_set_name_y  #125 (line in Coconut source)

                return y  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing):  #126 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return x  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _latest', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #129 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #129 (line in Coconut source)

        if e1.offset < e2.offset:  #136 (line in Coconut source)
            return e2  #136 (line in Coconut source)
        if e1.offset > e2.offset:  #137 (line in Coconut source)
            return e1  #137 (line in Coconut source)
        if _coconut.isinstance(e1, TrivialError) and _coconut.isinstance(e2, TrivialError):  #141 (line in Coconut source)
            _coconut_case_offset_0 = e1.offset  #141 (line in Coconut source)
            u1 = e1.unexpected  #141 (line in Coconut source)
            _coconut_case_x1_0 = e1.expected  #141 (line in Coconut source)
            u2 = e2.unexpected  #141 (line in Coconut source)
            _coconut_case_x2_0 = e2.expected  #141 (line in Coconut source)
            return TrivialError(_coconut_case_offset_0, _latest(u1, u2), _coconut_case_x1_0 | _coconut_case_x2_0)  #141 (line in Coconut source)
        if _coconut.isinstance(e1, FancyError) and _coconut.isinstance(e2, FancyError):  #142 (line in Coconut source)
            _coconut_case_offset_1 = e1.offset  #142 (line in Coconut source)
            _coconut_case_x1_1 = e1.errors  #142 (line in Coconut source)
            _coconut_case_x2_1 = e2.errors  #142 (line in Coconut source)
            return FancyError(_coconut_case_offset_1, _coconut_case_x1_1 | _coconut_case_x2_1)  #142 (line in Coconut source)
        if _coconut.isinstance(e1, FancyError):  #143 (line in Coconut source)
            _coconut_case_e1_0 = _coconut_sentinel  #143 (line in Coconut source)
            return _coconut_case_e1_0  #143 (line in Coconut source)
        _coconut_case_e2_0 = _coconut_sentinel  #144 (line in Coconut source)
        return _coconut_case_e2_0  #144 (line in Coconut source)


# Showing errors:


else:  #129 (line in Coconut source)
    @_coconut_match_params('0 e1, e2', {"e1": 'ParseError', "e2": 'ParseError', "return": 'ParseError'})  #129 (line in Coconut source)
    def mergeError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #129 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_2:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #136 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #136 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_15  #136 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_16  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_2 = True  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #136 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #136 (line in Coconut source)
                if e1.offset < e2.offset:  #136 (line in Coconut source)

                    return e2  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_2 = False  #136 (line in Coconut source)

        if not _coconut_match_check_2:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #137 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #137 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_17  #137 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_18  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #137 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #137 (line in Coconut source)
                if e1.offset > e2.offset:  #137 (line in Coconut source)

                    return e1  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_2 = False  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #138 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_20, TrivialError)):  #138 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TrivialError and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, TrivialError, 'TrivialError', 3)  #138 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TrivialError and _coconut.len(_coconut_match_temp_20) == 3 else _coconut_match_data_fields(_coconut_match_temp_20, TrivialError, 'TrivialError', 3)  #138 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #138 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_21[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_u1 = _coconut_match_temp_21[1]  #138 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_21[2]  #138 (line in Coconut source)
                        _coconut_match_set_name_u2 = _coconut_match_temp_22[1]  #138 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_22[2]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #138 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #138 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #138 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #138 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #138 (line in Coconut source)

                return TrivialError(offset, _latest(u1, u2), x1 | x2)  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2:  #142 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #142 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, FancyError)) and (_coconut.isinstance(_coconut_match_temp_24, FancyError)):  #142 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FancyError and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, FancyError, 'FancyError', 2)  #142 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FancyError and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FancyError, 'FancyError', 2)  #142 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #142 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_25[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_25[1]  #142 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_26[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #142 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #142 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #142 (line in Coconut source)

                return FancyError(offset, x1 | x2)  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e1" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], FancyError):  #143 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_match_args[0]  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #143 (line in Coconut source)

                return e1  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #144 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_27  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #144 (line in Coconut source)

                return e2  #144 (line in Coconut source)






        if _coconut_match_check_2 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeError', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




@overloaded  #150 (line in Coconut source)
def showErrorComponent(err: T.Any) -> str:  #151 (line in Coconut source)
    """
    showErrorComponent :: ShowErrorComponent e => e -> String
    -- how a custom error is shown, which is with str unless its type
    --  defines __showErrorComponent__
    """  #156 (line in Coconut source)
    return str(err)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorComponent)  #150 (line in Coconut source)


@overloaded  #160 (line in Coconut source)
def errorComponentLen(_: T.Any) -> int:  #161 (line in Coconut source)
    """
    errorComponentLen :: ShowErrorComponent e => e -> Int
    -- how many columns of the line to underline for a custom error, which is
    --  1 unless its type defines __errorComponentLen__
    """  #166 (line in Coconut source)
    return 1  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorComponentLen)  #160 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def showErrorItem(item: ErrorItem) -> str:  #170 (line in Coconut source)
    """
    showErrorItem :: VisualStream s => ErrorItem (Token s) -> String
    """  #173 (line in Coconut source)
    _coconut_case_match_to_1 = item  #174 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #175 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #175 (line in Coconut source)
        toks = _coconut_sentinel  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Tokens):  #175 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Tokens and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Tokens, 'Tokens', 1)  #175 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #175 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_28[0]  #175 (line in Coconut source)
            _coconut_case_match_check_1 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_1:  #175 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #175 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #175 (line in Coconut source)
        return _coconut_tail_call_of(showTokens)(toks)  #176 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #177 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_sentinel  #177 (line in Coconut source)
            label = _coconut_sentinel  #177 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Label):  #177 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Label and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Label, 'Label', 1)  #177 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #177 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_29[0]  #177 (line in Coconut source)
                _coconut_case_match_check_1 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_1:  #177 (line in Coconut source)
            label = _coconut_match_set_name_label  #177 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #177 (line in Coconut source)
            return label  #178 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #179 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is EndOfInput and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, EndOfInput, 'EndOfInput', 0)  #179 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #179 (line in Coconut source)
                _coconut_case_match_check_1 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #179 (line in Coconut source)
            return "end of input"  #180 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #174 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Tokens) or _coconut.isinstance(_coconut_case_match_to_1, Label) or _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #174 (line in Coconut source)
                _coconut.match_already_handled()  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #174 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #174 (line in Coconut source)
            try: assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #174 (line in Coconut source)
            finally: pass  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorItem)  #170 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _show_fancy(err: ErrorFancy) -> str:  #183 (line in Coconut source)
    _coconut_case_match_to_2 = err  #184 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #185 (line in Coconut source)
    if TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #185 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #185 (line in Coconut source)
        message = _coconut_sentinel  #185 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail):  #185 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorFail and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorFail, 'ErrorFail', 1)  #185 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #185 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_31[0]  #185 (line in Coconut source)
            _coconut_case_match_check_2 = True  #185 (line in Coconut source)
    if _coconut_case_match_check_2:  #185 (line in Coconut source)
        message = _coconut_match_set_name_message  #185 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #185 (line in Coconut source)
        return message  #186 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #187 (line in Coconut source)
            _coconut_match_set_name_ordering = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #187 (line in Coconut source)
            ordering = _coconut_sentinel  #187 (line in Coconut source)
            reference = _coconut_sentinel  #187 (line in Coconut source)
            actual = _coconut_sentinel  #187 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation):  #187 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorIndentation and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorIndentation, 'ErrorIndentation', 3)  #187 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #187 (line in Coconut source)
                _coconut_match_set_name_ordering = _coconut_match_temp_32[0]  #187 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_32[1]  #187 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_32[2]  #187 (line in Coconut source)
                _coconut_case_match_check_2 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_2:  #187 (line in Coconut source)
            ordering = _coconut_match_set_name_ordering  #187 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #187 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #187 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
            return f"incorrect indentation (got {actual}, should be {_order_words[type(ordering)]} {reference})"  #188 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #189 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #189 (line in Coconut source)
            error = _coconut_sentinel  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #189 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorCustom and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorCustom, 'ErrorCustom', 1)  #189 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #189 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_33[0]  #189 (line in Coconut source)
                _coconut_case_match_check_2 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_2:  #189 (line in Coconut source)
            error = _coconut_match_set_name_error  #189 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
            return _coconut_tail_call_of(showErrorComponent)(error)  #190 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #184 (line in Coconut source)
        if TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #184 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #184 (line in Coconut source)
                _coconut.match_already_handled()  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #184 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #184 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #184 (line in Coconut source)
            finally: pass  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_fancy)  #183 (line in Coconut source)


_order_words: T.Dict[T.Any, str] = {LT: "less than", EQ: "equal to", GT: "greater than"}  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


def _fancy_key(err: ErrorFancy) -> T.Any:  #196 (line in Coconut source)
    _coconut_case_match_to_3 = err  #197 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #198 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #198 (line in Coconut source)
        message = _coconut_sentinel  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail):  #198 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorFail and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorFail, 'ErrorFail', 1)  #198 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_34[0]  #198 (line in Coconut source)
            _coconut_case_match_check_3 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_3:  #198 (line in Coconut source)
        message = _coconut_match_set_name_message  #198 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #198 (line in Coconut source)
        return (0, message)  #199 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #200 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut_sentinel  #200 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut_sentinel  #200 (line in Coconut source)
            reference = _coconut_sentinel  #200 (line in Coconut source)
            actual = _coconut_sentinel  #200 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation):  #200 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorIndentation and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorIndentation, 'ErrorIndentation', 3)  #200 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #200 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_35[1]  #200 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_35[2]  #200 (line in Coconut source)
                _coconut_case_match_check_3 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_3:  #200 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #200 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #200 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #200 (line in Coconut source)
            return (1, f"{reference:9} {actual:9}")  #201 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #202 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #202 (line in Coconut source)
            error = _coconut_sentinel  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #202 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorCustom and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorCustom, 'ErrorCustom', 1)  #202 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #202 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_36[0]  #202 (line in Coconut source)
                _coconut_case_match_check_3 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_3:  #202 (line in Coconut source)
            error = _coconut_match_set_name_error  #202 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #202 (line in Coconut source)
            return (2, showErrorComponent(error))  #203 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #197 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #197 (line in Coconut source)
            finally: pass  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fancy_key)  #196 (line in Coconut source)


def _or_list(xs: T.List[str]) -> str:  #206 (line in Coconut source)
    return (" or ".join(xs) if len(xs) <= 2  #207 (line in Coconut source)
        else ", ".join(xs[:-1]) + ", or " + xs[-1])  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_list)  #206 (line in Coconut source)


def _show_items(prefix: str, items: _coconut.typing.Iterable[ErrorItem]) -> str:  #212 (line in Coconut source)
    _coconut_where_shown_0 = sorted({showErrorItem(item) for item in items})  #214 (line in Coconut source)


    return f"{prefix} {_or_list(_coconut_where_shown_0)}\n" if _coconut_where_shown_0 else ""  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #212 (line in Coconut source)


def parseErrorTextPretty(err: ParseError) -> str:  #217 (line in Coconut source)
    """
    parseErrorTextPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error's message, without its position
    """  #221 (line in Coconut source)
    _coconut_case_match_to_4 = err  #222 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #223 (line in Coconut source)
        _coconut_match_set_name_unexpected = _coconut_sentinel  #223 (line in Coconut source)
        _coconut_match_set_name_expected = _coconut_sentinel  #223 (line in Coconut source)
        unexpected = _coconut_sentinel  #223 (line in Coconut source)
        expected = _coconut_sentinel  #223 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, TrivialError):  #223 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is TrivialError and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, TrivialError, 'TrivialError', 3)  #223 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #223 (line in Coconut source)
            _coconut_match_set_name_unexpected = _coconut_match_temp_37[1]  #223 (line in Coconut source)
            _coconut_match_set_name_expected = _coconut_match_temp_37[2]  #223 (line in Coconut source)
            _coconut_case_match_check_4 = True  #223 (line in Coconut source)
    if _coconut_case_match_check_4:  #223 (line in Coconut source)
        unexpected = _coconut_match_set_name_unexpected  #223 (line in Coconut source)
        expected = _coconut_match_set_name_expected  #223 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #223 (line in Coconut source)
        return (  #224 (line in Coconut source)
            _show_items(  #225 (line in Coconut source)
                "unexpected", (unexpected.x,) if (isinstance)(unexpected, Just) else ())  #226 (line in Coconut source)
            + _show_items("expecting", expected)  #228 (line in Coconut source)
            ) or "unknown parse error\n"  #229 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #230 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #230 (line in Coconut source)
            errors = _coconut_sentinel  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #230 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is FancyError and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, FancyError, 'FancyError', 2)  #230 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_38[1]  #230 (line in Coconut source)
                _coconut_case_match_check_4 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_4:  #230 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #230 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #230 (line in Coconut source)
            return "".join(  #231 (line in Coconut source)
                (line + "\n" for line in map(_show_fancy, sorted(errors, key=_fancy_key)))  #232 (line in Coconut source)
                ) or "unknown fancy parse error\n"  #233 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #222 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, TrivialError) or _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #222 (line in Coconut source)
                _coconut.match_already_handled()  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #222 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #222 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (TrivialError, FancyError))  #222 (line in Coconut source)
            finally: pass  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorTextPretty)  #217 (line in Coconut source)


def parseErrorPretty(err: ParseError) -> str:  #236 (line in Coconut source)
    """
    parseErrorPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error with its offset (which is all that's known without the input)
    """  #240 (line in Coconut source)
    return f"offset={err.offset}:\n{parseErrorTextPretty(err)}"  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorPretty)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _error_length(err: ParseError) -> int:  #244 (line in Coconut source)
    _coconut_case_match_to_5 = err  #245 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #246 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut_sentinel  #246 (line in Coconut source)
        toks = _coconut_sentinel  #246 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, TrivialError):  #246 (line in Coconut source)
        _coconut_match_temp_39 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #246 (line in Coconut source)
        if _coconut_match_temp_39 is not None:  #246 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_temp_39[1]  #246 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_40, Just):  #246 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #246 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41[0]  #246 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Tokens):  #246 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Tokens and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, Tokens, 'Tokens', 1)  #246 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #246 (line in Coconut source)
                            _coconut_match_set_name_toks = _coconut_match_temp_43[0]  #246 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #246 (line in Coconut source)
    if _coconut_case_match_check_5:  #246 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #246 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #246 (line in Coconut source)
        return _coconut_tail_call_of(tokensLength)(toks)  #247 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, TrivialError):  #248 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #248 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #248 (line in Coconut source)
                _coconut_case_match_check_5 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #248 (line in Coconut source)
            return 1  #249 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #250 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut_sentinel  #250 (line in Coconut source)
            errors = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #250 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is FancyError and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, FancyError, 'FancyError', 2)  #250 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_45[1]  #250 (line in Coconut source)
                _coconut_case_match_check_5 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_5:  #250 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #250 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #250 (line in Coconut source)
            return max(  #251 (line in Coconut source)
                [1,]  #252 (line in Coconut source)
                + [  #253 (line in Coconut source)
                    errorComponentLen(e.error)  #254 (line in Coconut source)
                    for e in errors  #255 (line in Coconut source)
                    if (isinstance)(e, ErrorCustom)])  #256 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, TrivialError) or _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #245 (line in Coconut source)
                _coconut.match_already_handled()  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #245 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #245 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (TrivialError, FancyError))  #245 (line in Coconut source)
            finally: pass  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_length)  #244 (line in Coconut source)


def errorBundlePrettyWith(  #261 (line in Coconut source)
    format: _coconut.typing.Callable[[Maybe[str], SourcePos, ParseError], str],  #262 (line in Coconut source)
    bundle: ParseErrorBundle  #263 (line in Coconut source)
    ) -> str:  #264 (line in Coconut source)
    """
    errorBundlePrettyWith :: (Maybe String -> SourcePos -> ParseError s e -> String) -> ParseErrorBundle s e -> String
    -- shows each error with a function of the line it's on, its position,
    --  and the error itself
    """  #269 (line in Coconut source)
    _coconut_where_errors_0 = [bundle.bundleErrors.head,] + bundle.bundleErrors.tail  #273 (line in Coconut source)
    _coconut_where_sources_0 = _moves(map(errorOffset, _coconut_where_errors_0), _source(bundle.bundlePosState))  #274 (line in Coconut source)


    return "".join(  #270 (line in Coconut source)
        map(lambda src, err: format(_line_at(src), src.pos, err), _coconut_where_sources_0, _coconut_where_errors_0))  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyWith)  #261 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    def _show_line(line: Maybe[str], pos: SourcePos, length: int) -> str:  #277 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #277 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #277 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(line, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #277 (line in Coconut source)
                pass  #277 (line in Coconut source)
            else:  #277 (line in Coconut source)
                _coconut.match_must_be_total(line)  #277 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #280 (line in Coconut source)
        if _coconut.is_instance(line, _coconut_case_instance_2):  #280 (line in Coconut source)
            return ""  #280 (line in Coconut source)
        if _coconut.isinstance(line, Just):  #281 (line in Coconut source)
            _coconut_case_line_0 = _coconut.fields_of(Just)(line)[0]  #281 (line in Coconut source)
            _coconut_where_number_0 = str(pos.sourceLine)  #284 (line in Coconut source)
            _coconut_where_margin_0 = " " * (len(_coconut_where_number_0) + 1)  #285 (line in Coconut source)
            _coconut_where_before_0 = pos.sourceColumn - 1  #286 (line in Coconut source)
            _coconut_where_width_0 = max(1, min(length, stringLength(_coconut_case_line_0) - _coconut_where_before_0 + 1))  #287 (line in Coconut source)


            return (f"{_coconut_where_margin_0}|\n{_coconut_where_number_0} | {_coconut_case_line_0}\n{_coconut_where_margin_0}| {' ' * _coconut_where_before_0}{'^' * _coconut_where_width_0}\n")  #282 (line in Coconut source)

        raise _coconut.NotImplementedError  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    @_coconut_match_params('1 line, pos, length', {"line": 'Maybe[str]', "pos": 'SourcePos', "length": 'int', "return": 'str'})  #277 (line in Coconut source)
    def _show_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #277 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        if not _coconut_match_check_3:  #280 (line in Coconut source)
            if _coconut_match_args_len == 3:  #280 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Nothing):  #280 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_3 = True  #280 (line in Coconut source)
            if _coconut_match_check_3:  #280 (line in Coconut source)

                return ""  #280 (line in Coconut source)

        if not _coconut_match_check_3:  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("length" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #281 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("length")  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Just):  #281 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_48, Just, 'Just', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_49  #281 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_50  #281 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_51[0]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_3 = True  #281 (line in Coconut source)
            if _coconut_match_check_3:  #281 (line in Coconut source)
                line = _coconut_match_set_name_line  #281 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #281 (line in Coconut source)
                length = _coconut_match_set_name_length  #281 (line in Coconut source)

                _coconut_where_number_0 = str(pos.sourceLine)  #284 (line in Coconut source)
                _coconut_where_margin_0 = " " * (len(_coconut_where_number_0) + 1)  #285 (line in Coconut source)
                _coconut_where_before_0 = pos.sourceColumn - 1  #286 (line in Coconut source)
                _coconut_where_width_0 = max(1, min(length, stringLength(line) - _coconut_where_before_0 + 1))  #287 (line in Coconut source)


                return (f"{_coconut_where_margin_0}|\n{_coconut_where_number_0} | {line}\n{_coconut_where_margin_0}| {' ' * _coconut_where_before_0}{'^' * _coconut_where_width_0}\n")  #282 (line in Coconut source)


        if _coconut_match_check_3 is False:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_line', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




def errorBundlePretty(bundle: ParseErrorBundle) -> str:  #290 (line in Coconut source)
    """
    errorBundlePretty :: (VisualStream s, TraversableStream s, ShowErrorComponent e) => ParseErrorBundle s e -> String
    -- every error, with its position and the line it's on
    """  #294 (line in Coconut source)
    return errorBundlePrettyWith(  #295 (line in Coconut source)
        lambda line, pos, err: (  #296 (line in Coconut source)
            f"\n{sourcePosPretty(pos)}:\n{_show_line(line, pos, _error_length(err))}{parseErrorTextPretty(err)}"),  #297 (line in Coconut source)
        bundle  #299 (line in Coconut source)
        )[1:]  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePretty)  #290 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def errorBundlePrettyForGhcPreProcessors(bundle: ParseErrorBundle) -> str:  #303 (line in Coconut source)
    """
    errorBundlePrettyForGhcPreProcessors :: ... => ParseErrorBundle s e -> String
    -- each error as name:line:column:message, as compilers show them
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePrettyWith)(  #308 (line in Coconut source)
        lambda _, pos, err:  #309 (line in Coconut source)
            ((lambda lines: lines[0] if len(lines) == 1 else  #311 (line in Coconut source)
            (lambda message: f"{sourcePosPretty(pos)}:{message}")(  #314 (line in Coconut source)
            "\n".join(  #311 (line in Coconut source)
                (" " + line for line in lines))))(  #312 (line in Coconut source)
            parseErrorTextPretty(err).splitlines())),  #310 (line in Coconut source)
        bundle)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyForGhcPreProcessors)  #303 (line in Coconut source)


def attachSourcePos(  #320 (line in Coconut source)
    offset: _coconut.typing.Callable[[T.Any], int],  #321 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #322 (line in Coconut source)
    pst: PosState) -> (  #323 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, SourcePos])], PosState]):  #324 (line in Coconut source)
    """
    attachSourcePos :: (Traversable t, TraversableStream s) => (a -> Int) -> t a -> PosState s -> (t (a, SourcePos), PosState s)
    -- pairs each item with the position of its offset (the items must be in
    --  the order of their offsets)
    """  #329 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #331 (line in Coconut source)
    _coconut_where_start_0 = _source(pst)  #332 (line in Coconut source)
    _coconut_where_sources_1 = _moves(map(offset, _coconut_where_items_0), _coconut_where_start_0)  #333 (line in Coconut source)


    return (list(zip(_coconut_where_items_0, map(((lambda _coconut_obj: _coconut_obj.pos) if TYPE_CHECKING else _coconut.operator.attrgetter("pos")), _coconut_where_sources_1))), _pos_state(([_coconut_where_start_0,] + _coconut_where_sources_1)[-1]))  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(attachSourcePos)  #320 (line in Coconut source)


__all__ = [  #336 (line in Coconut source)
    "Tokens",  #337 (line in Coconut source)
    "Label",  #338 (line in Coconut source)
    "EndOfInput",  #339 (line in Coconut source)
    "ErrorFail",  #340 (line in Coconut source)
    "ErrorIndentation",  #341 (line in Coconut source)
    "ErrorCustom",  #342 (line in Coconut source)
    "TrivialError",  #343 (line in Coconut source)
    "FancyError",  #344 (line in Coconut source)
    "ErrorItem",  #345 (line in Coconut source)
    "ErrorFancy",  #346 (line in Coconut source)
    "ParseError",  #347 (line in Coconut source)
    "ParseErrorBundle",  #348 (line in Coconut source)
    "mapParseError",  #349 (line in Coconut source)
    "errorOffset",  #350 (line in Coconut source)
    "setErrorOffset",  #351 (line in Coconut source)
    "mergeError",  #352 (line in Coconut source)
    "showErrorComponent",  #353 (line in Coconut source)
    "errorComponentLen",  #354 (line in Coconut source)
    "showErrorItem",  #355 (line in Coconut source)
    "parseErrorTextPretty",  #356 (line in Coconut source)
    "parseErrorPretty",  #357 (line in Coconut source)
    "errorBundlePrettyWith",  #358 (line in Coconut source)
    "errorBundlePretty",  #359 (line in Coconut source)
    "errorBundlePrettyForGhcPreProcessors",  #360 (line in Coconut source)
    "attachSourcePos"]  #361 (line in Coconut source)
