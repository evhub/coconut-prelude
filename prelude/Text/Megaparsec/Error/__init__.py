#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90f192d3

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_ErrorItem = _coconut.class_named(_coconut_py_str('ErrorItem'))(_coconut_union_ErrorItem)  #31 (line in Coconut source)
class Tokens(_coconut_union_ErrorItem, _coconut.NamedTuple("Tokens", [("tokens", 'T.Any')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('tokens',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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
class Label(_coconut_union_ErrorItem, _coconut.NamedTuple("Label", [("label", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('label',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)



if TYPE_CHECKING:  #31 (line in Coconut source)
    ErrorItem: _coconut.typing.TypeAlias = Tokens | Label | EndOfInput  #31 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_ErrorFancy = _coconut.class_named(_coconut_py_str('ErrorFancy'))(_coconut_union_ErrorFancy)  #42 (line in Coconut source)
class ErrorFail(_coconut_union_ErrorFancy, _coconut.NamedTuple("ErrorFail", [("message", 'str')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('message',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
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
class ErrorIndentation(_coconut_union_ErrorFancy, _coconut.NamedTuple("ErrorIndentation", [("ordering", 'Ordering'), ("reference", 'Pos'), ("actual", 'Pos')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('ordering', 'reference', 'actual')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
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
class ErrorCustom(_coconut_union_ErrorFancy, _coconut.NamedTuple("ErrorCustom", [("error", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('error',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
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
    ErrorFancy: _coconut.typing.TypeAlias = ErrorFail | ErrorIndentation | ErrorCustom  #42 (line in Coconut source)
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

    @_coconut_tco  #70 (line in Coconut source)
    def __mappend__(self: ParseError, other: ParseError) -> ParseError:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return _coconut_tail_call_of(mergeError)(self, other)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __mempty__() -> ParseError:  #73 (line in Coconut source)
        return TrivialError(0, nothing, _coconut.frozenset())  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __str__(self: ParseError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return _coconut_tail_call_of(parseErrorPretty)(self)  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ParseError = _coconut.class_named(_coconut_py_str('ParseError'))(_coconut_union_ParseError)  #53 (line in Coconut source)
class TrivialError(_coconut_union_ParseError, _coconut.NamedTuple("TrivialError", [("offset", 'int'), ("unexpected", 'Maybe[ErrorItem]'), ("expected", 'T.FrozenSet[ErrorItem]')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('offset', 'unexpected', 'expected')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        offset: int  #61 (line in Coconut source)
        unexpected: Maybe[ErrorItem]  #61 (line in Coconut source)
        expected: T.FrozenSet[ErrorItem]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, unexpected, expected,) = _coconut.data_field_getters(3)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'unexpected', 'expected'))  #61 (line in Coconut source)

class FancyError(_coconut_union_ParseError, _coconut.NamedTuple("FancyError", [("offset", 'int'), ("errors", 'T.FrozenSet[ErrorFancy]')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('offset', 'errors')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        offset: int  #67 (line in Coconut source)
        errors: T.FrozenSet[ErrorFancy]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, errors,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'errors'))  #67 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    ParseError: _coconut.typing.TypeAlias = TrivialError | FancyError  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_ParseError.__union_variants__ = (TrivialError, FancyError)  #53 (line in Coconut source)
    _coconut_union_ParseError.__union__ = _coconut_union_ParseError  #53 (line in Coconut source)
    ParseError = _coconut_union_ParseError  #53 (line in Coconut source)

class ParseErrorBundle(_coconut.NamedTuple("ParseErrorBundle", [("bundleErrors", 'NonEmpty[ParseError]'), ("bundlePosState", 'PosState')])):  #78 (line in Coconut source)
    """
    data ParseErrorBundle s e = ParseErrorBundle {bundleErrors :: NonEmpty (ParseError s e),
                                                  bundlePosState :: PosState s}
    -- errors in the order of their offsets, with what it takes to show them
    """  #83 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('bundleErrors', 'bundlePosState')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        bundleErrors: NonEmpty[ParseError]  #78 (line in Coconut source)
        bundlePosState: PosState  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bundleErrors, bundlePosState,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __str__(self) -> str:  #84 (line in Coconut source)
        return _coconut_tail_call_of(errorBundlePretty)(self)  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bundleErrors', 'bundlePosState'))  #84 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    def mapParseError(func: _coconut.typing.Callable[[T.Any], T.Any], err: ParseError) -> ParseError:  #87 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #87 (line in Coconut source)

        if _coconut.isinstance(err, FancyError):  #93 (line in Coconut source)
            offset = err.offset  #93 (line in Coconut source)
            errors = err.errors  #93 (line in Coconut source)
            return FancyError(  #93 (line in Coconut source)
                offset,  #94 (line in Coconut source)
                frozenset(  #95 (line in Coconut source)
                    (ErrorCustom(func(e.error)) if (_coconut.isinstance)(e, ErrorCustom) else e  #96 (line in Coconut source)
                    for e in errors)))  #97 (line in Coconut source)
        return err  #100 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_match_params('0 func, err', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "err": 'ParseError', "return": 'ParseError'})  #87 (line in Coconut source)
    def mapParseError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    mapParseError :: Ord e' => (e -> e') -> ParseError s e -> ParseError s e'
    -- changes the custom errors
    """  #87 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FancyError):  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FancyError and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FancyError, 'FancyError', 2)  #93 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_1[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_1[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #93 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #93 (line in Coconut source)

                return FancyError(  #93 (line in Coconut source)
                    offset,  #94 (line in Coconut source)
                    frozenset(  #95 (line in Coconut source)
                        (ErrorCustom(func(e.error)) if (_coconut.isinstance)(e, ErrorCustom) else e  #96 (line in Coconut source)
                        for e in errors)))  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #100 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                err = _coconut_match_set_name_err  #100 (line in Coconut source)

                return err  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapParseError', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




errorOffset = ((lambda _coconut_obj: _coconut_obj.offset) if TYPE_CHECKING else _coconut.operator.attrgetter("offset"))  #103 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def setErrorOffset(offset: int, err: ParseError) -> ParseError:  #106 (line in Coconut source)
    """
    setErrorOffset :: Int -> ParseError s e -> ParseError s e
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(err._replace)(offset=offset)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setErrorOffset)  #106 (line in Coconut source)


def _item_key(item: ErrorItem) -> T.Any:  #113 (line in Coconut source)
    _coconut_case_match_to_0 = item  #114 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #115 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut.unmatched  #115 (line in Coconut source)
        toks = _coconut.unmatched  #115 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Tokens):  #115 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Tokens and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Tokens, 'Tokens', 1)  #115 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #115 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_3[0]  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_0:  #115 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
        return (0, toks if (_coconut.isinstance)(toks, (str, bytes)) else str(toks))  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
            _coconut_match_set_name_label = _coconut.unmatched  #117 (line in Coconut source)
            label = _coconut.unmatched  #117 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Label):  #117 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Label and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Label, 'Label', 1)  #117 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #117 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_4[0]  #117 (line in Coconut source)
                _coconut_case_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_0:  #117 (line in Coconut source)
            label = _coconut_match_set_name_label  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
            return (1, label)  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #119 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is EndOfInput and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, EndOfInput, 'EndOfInput', 0)  #119 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #119 (line in Coconut source)
                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
            return (2, "")  #120 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Tokens) or _coconut.isinstance(_coconut_case_match_to_0, Label) or _coconut.isinstance(_coconut_case_match_to_0, EndOfInput):  #114 (line in Coconut source)
                _coconut.match_already_handled()  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #114 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #114 (line in Coconut source)
            assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_key)  #113 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _latest(x: Maybe[ErrorItem], y: Maybe[ErrorItem]) -> Maybe[ErrorItem]:  #123 (line in Coconut source)
        """The greater of two unexpected items."""  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #123 (line in Coconut source)
                _coconut.match_unhandled(x)  #123 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #123 (line in Coconut source)
                    pass  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_unhandled(x)  #123 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #123 (line in Coconut source)
                    pass  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #123 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #126 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #126 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #126 (line in Coconut source)
            return Just(max(_coconut_case_y_0, _coconut_case_x_0, key=_item_key))  #126 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #127 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #127 (line in Coconut source)
            return _coconut_case_y_1  #127 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #128 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #128 (line in Coconut source)
            return _coconut_case_x_1  #128 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[ErrorItem]', "y": 'Maybe[ErrorItem]', "return": 'Maybe[ErrorItem]'})  #123 (line in Coconut source)
    def _latest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """The greater of two unexpected items."""  #123 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2:  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #126 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #126 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #126 (line in Coconut source)
                        _coconut_match_check_1 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                y = _coconut_match_set_name_y  #126 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(y, x, key=_item_key))  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #127 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #127 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_1 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #127 (line in Coconut source)
                        _coconut_match_check_1 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                y = _coconut_match_set_name_y  #127 (line in Coconut source)

                return y  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #128 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #128 (line in Coconut source)
                        _coconut_match_check_1 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Nothing, 'Nothing', 0, ())  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return x  #128 (line in Coconut source)



        if not _coconut_match_check_1:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _latest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #123 (line in Coconut source)




if TYPE_CHECKING:  #131 (line in Coconut source)
    def mergeError(e1: ParseError, e2: ParseError) -> ParseError:  #131 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #131 (line in Coconut source)

        if e1.offset < e2.offset:  #138 (line in Coconut source)
            return e2  #138 (line in Coconut source)
        if e1.offset > e2.offset:  #139 (line in Coconut source)
            return e1  #139 (line in Coconut source)
        if _coconut.isinstance(e1, TrivialError) and _coconut.isinstance(e2, TrivialError):  #143 (line in Coconut source)
            _coconut_case_offset_0 = e1.offset  #143 (line in Coconut source)
            u1 = e1.unexpected  #143 (line in Coconut source)
            _coconut_case_x1_0 = e1.expected  #143 (line in Coconut source)
            u2 = e2.unexpected  #143 (line in Coconut source)
            _coconut_case_x2_0 = e2.expected  #143 (line in Coconut source)
            return TrivialError(_coconut_case_offset_0, _latest(u1, u2), _coconut_case_x1_0 | _coconut_case_x2_0)  #143 (line in Coconut source)
        if _coconut.isinstance(e1, FancyError) and _coconut.isinstance(e2, FancyError):  #144 (line in Coconut source)
            _coconut_case_offset_1 = e1.offset  #144 (line in Coconut source)
            _coconut_case_x1_1 = e1.errors  #144 (line in Coconut source)
            _coconut_case_x2_1 = e2.errors  #144 (line in Coconut source)
            return FancyError(_coconut_case_offset_1, _coconut_case_x1_1 | _coconut_case_x2_1)  #144 (line in Coconut source)
        if _coconut.isinstance(e1, FancyError):  #145 (line in Coconut source)
            _coconut_case_e1_0 = e1  #145 (line in Coconut source)
            return _coconut_case_e1_0  #145 (line in Coconut source)
        _coconut_case_e2_0 = _coconut_sentinel  #146 (line in Coconut source)
        return _coconut_case_e2_0  #146 (line in Coconut source)


# Showing errors:


else:  #131 (line in Coconut source)
    @_coconut_match_params('0 e1, e2', {"e1": 'ParseError', "e2": 'ParseError', "return": 'ParseError'})  #131 (line in Coconut source)
    def mergeError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """
    mergeError :: (Stream s, Ord e) => ParseError s e -> ParseError s e -> ParseError s e
    -- the error that got further, or both if they're at the same offset
    --  (where a fancy error hides a trivial one)
    """  #131 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #131 (line in Coconut source)
        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #138 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #138 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_15  #138 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_16  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #138 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #138 (line in Coconut source)
                if e1.offset < e2.offset:  #138 (line in Coconut source)

                    return e2  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_2 = False  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e1")  #139 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #139 (line in Coconut source)
                _coconut_match_set_name_e1 = _coconut_match_temp_17  #139 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_18  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #139 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #139 (line in Coconut source)
                if e1.offset > e2.offset:  #139 (line in Coconut source)

                    return e1  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    _coconut_match_check_2 = False  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #140 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, TrivialError)) and (_coconut.isinstance(_coconut_match_temp_20, TrivialError)):  #140 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is TrivialError and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, TrivialError, 'TrivialError', 3)  #140 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TrivialError and _coconut.len(_coconut_match_temp_20) == 3 else _coconut_match_data_fields(_coconut_match_temp_20, TrivialError, 'TrivialError', 3)  #140 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #140 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_21[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_u1 = _coconut_match_temp_21[1]  #140 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_21[2]  #140 (line in Coconut source)
                        _coconut_match_set_name_u2 = _coconut_match_temp_22[1]  #140 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_22[2]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #140 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #140 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #140 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #140 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #140 (line in Coconut source)

                return TrivialError(offset, _latest(u1, u2), x1 | x2)  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 2:  #144 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #144 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, FancyError)) and (_coconut.isinstance(_coconut_match_temp_24, FancyError)):  #144 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FancyError and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, FancyError, 'FancyError', 2)  #144 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is FancyError and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, FancyError, 'FancyError', 2)  #144 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #144 (line in Coconut source)
                        _coconut_match_set_name_offset = _coconut_match_temp_25[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_x1 = _coconut_match_temp_25[1]  #144 (line in Coconut source)
                        _coconut_match_set_name_x2 = _coconut_match_temp_26[1]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #144 (line in Coconut source)
                x1 = _coconut_match_set_name_x1  #144 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #144 (line in Coconut source)

                return FancyError(offset, x1 | x2)  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e1" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], FancyError):  #145 (line in Coconut source)
                    _coconut_match_set_name_e1 = _coconut_match_args[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                e1 = _coconut_match_set_name_e1  #145 (line in Coconut source)

                return e1  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e2" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e2")  #146 (line in Coconut source)
                _coconut_match_set_name_e2 = _coconut_match_temp_27  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                e2 = _coconut_match_set_name_e2  #146 (line in Coconut source)

                return e2  #146 (line in Coconut source)






        if _coconut_match_check_2 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeError', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




@overloaded  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
def showErrorComponent(err: T.Any) -> str:  #153 (line in Coconut source)
    """
    showErrorComponent :: ShowErrorComponent e => e -> String
    -- how a custom error is shown, which is with str unless its type
    --  defines __showErrorComponent__
    """  #158 (line in Coconut source)
    return str(err)  #159 (line in Coconut source)



@overloaded  #162 (line in Coconut source)
@_coconut_lazy_annotated  #163 (line in Coconut source)
def errorComponentLen(_: T.Any) -> int:  #163 (line in Coconut source)
    """
    errorComponentLen :: ShowErrorComponent e => e -> Int
    -- how many columns of the line to underline for a custom error, which is
    --  1 unless its type defines __errorComponentLen__
    """  #168 (line in Coconut source)
    return 1  #169 (line in Coconut source)



@_coconut_tco  #172 (line in Coconut source)
def showErrorItem(item: ErrorItem) -> str:  #172 (line in Coconut source)
    """
    showErrorItem :: VisualStream s => ErrorItem (Token s) -> String
    """  #175 (line in Coconut source)
    _coconut_case_match_to_1 = item  #176 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #177 (line in Coconut source)
        _coconut_match_set_name_toks = _coconut.unmatched  #177 (line in Coconut source)
        toks = _coconut.unmatched  #177 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Tokens):  #177 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Tokens and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Tokens, 'Tokens', 1)  #177 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #177 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut_match_temp_28[0]  #177 (line in Coconut source)
            _coconut_case_match_check_1 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_1:  #177 (line in Coconut source)
        toks = _coconut_match_set_name_toks  #177 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #177 (line in Coconut source)
        return _coconut_tail_call_of(showTokens)(toks)  #178 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #179 (line in Coconut source)
            _coconut_match_set_name_label = _coconut.unmatched  #179 (line in Coconut source)
            label = _coconut.unmatched  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Label):  #179 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Label and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Label, 'Label', 1)  #179 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #179 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_29[0]  #179 (line in Coconut source)
                _coconut_case_match_check_1 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_1:  #179 (line in Coconut source)
            label = _coconut_match_set_name_label  #179 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #179 (line in Coconut source)
            return label  #180 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #181 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #181 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is EndOfInput and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, EndOfInput, 'EndOfInput', 0)  #181 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #181 (line in Coconut source)
                _coconut_case_match_check_1 = True  #181 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #181 (line in Coconut source)
            return "end of input"  #182 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #176 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Tokens) or _coconut.isinstance(_coconut_case_match_to_1, Label) or _coconut.isinstance(_coconut_case_match_to_1, EndOfInput):  #176 (line in Coconut source)
                _coconut.match_already_handled()  #176 (line in Coconut source)
            else:  #176 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #176 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #176 (line in Coconut source)
            assert not _coconut.isinstance(item, (Tokens, Label, EndOfInput))  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorItem)  #172 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _show_fancy(err: ErrorFancy) -> str:  #185 (line in Coconut source)
    _coconut_case_match_to_2 = err  #186 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #187 (line in Coconut source)
    if TYPE_CHECKING:  #187 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #187 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #187 (line in Coconut source)
        message = _coconut.unmatched  #187 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail):  #187 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorFail and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorFail, 'ErrorFail', 1)  #187 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #187 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_31[0]  #187 (line in Coconut source)
            _coconut_case_match_check_2 = True  #187 (line in Coconut source)
    if _coconut_case_match_check_2:  #187 (line in Coconut source)
        message = _coconut_match_set_name_message  #187 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
        return message  #188 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #189 (line in Coconut source)
            _coconut_match_set_name_ordering = _coconut.unmatched  #189 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut.unmatched  #189 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut.unmatched  #189 (line in Coconut source)
            ordering = _coconut.unmatched  #189 (line in Coconut source)
            reference = _coconut.unmatched  #189 (line in Coconut source)
            actual = _coconut.unmatched  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation):  #189 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorIndentation and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorIndentation, 'ErrorIndentation', 3)  #189 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #189 (line in Coconut source)
                _coconut_match_set_name_ordering = _coconut_match_temp_32[0]  #189 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_32[1]  #189 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_32[2]  #189 (line in Coconut source)
                _coconut_case_match_check_2 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_2:  #189 (line in Coconut source)
            ordering = _coconut_match_set_name_ordering  #189 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #189 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #189 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
            return f"incorrect indentation (got {actual}, should be {_order_words[type(ordering)]} {reference})"  #190 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #191 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #191 (line in Coconut source)
            error = _coconut.unmatched  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #191 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is ErrorCustom and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, ErrorCustom, 'ErrorCustom', 1)  #191 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #191 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_33[0]  #191 (line in Coconut source)
                _coconut_case_match_check_2 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_2:  #191 (line in Coconut source)
            error = _coconut_match_set_name_error  #191 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
            return _coconut_tail_call_of(showErrorComponent)(error)  #192 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #186 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_2, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_2, ErrorCustom):  #186 (line in Coconut source)
                _coconut.match_already_handled()  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #186 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #186 (line in Coconut source)
            assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_fancy)  #185 (line in Coconut source)


_order_words: T.Dict[T.Any, str] = {LT: "less than", EQ: "equal to", GT: "greater than"}  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


def _fancy_key(err: ErrorFancy) -> T.Any:  #198 (line in Coconut source)
    _coconut_case_match_to_3 = err  #199 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #200 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #200 (line in Coconut source)
        message = _coconut.unmatched  #200 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail):  #200 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorFail and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorFail, 'ErrorFail', 1)  #200 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #200 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_34[0]  #200 (line in Coconut source)
            _coconut_case_match_check_3 = True  #200 (line in Coconut source)
    if _coconut_case_match_check_3:  #200 (line in Coconut source)
        message = _coconut_match_set_name_message  #200 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #200 (line in Coconut source)
        return (0, message)  #201 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #202 (line in Coconut source)
            _coconut_match_set_name_reference = _coconut.unmatched  #202 (line in Coconut source)
            _coconut_match_set_name_actual = _coconut.unmatched  #202 (line in Coconut source)
            reference = _coconut.unmatched  #202 (line in Coconut source)
            actual = _coconut.unmatched  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation):  #202 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorIndentation and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorIndentation, 'ErrorIndentation', 3)  #202 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #202 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_temp_35[1]  #202 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_35[2]  #202 (line in Coconut source)
                _coconut_case_match_check_3 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_3:  #202 (line in Coconut source)
            reference = _coconut_match_set_name_reference  #202 (line in Coconut source)
            actual = _coconut_match_set_name_actual  #202 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #202 (line in Coconut source)
            return (1, f"{reference:9} {actual:9}")  #203 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #204 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #204 (line in Coconut source)
            error = _coconut.unmatched  #204 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #204 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is ErrorCustom and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, ErrorCustom, 'ErrorCustom', 1)  #204 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #204 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_36[0]  #204 (line in Coconut source)
                _coconut_case_match_check_3 = True  #204 (line in Coconut source)
        if _coconut_case_match_check_3:  #204 (line in Coconut source)
            error = _coconut_match_set_name_error  #204 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #204 (line in Coconut source)
            return (2, showErrorComponent(error))  #205 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, ErrorFail) or _coconut.isinstance(_coconut_case_match_to_3, ErrorIndentation) or _coconut.isinstance(_coconut_case_match_to_3, ErrorCustom):  #199 (line in Coconut source)
                _coconut.match_already_handled()  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #199 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #199 (line in Coconut source)
            assert not _coconut.isinstance(err, (ErrorFail, ErrorIndentation, ErrorCustom))  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fancy_key)  #198 (line in Coconut source)


def _or_list(xs: T.List[str]) -> str:  #208 (line in Coconut source)
    return (" or ".join(xs) if len(xs) <= 2  #209 (line in Coconut source)
        else ", ".join(xs[:-1]) + ", or " + xs[-1])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_list)  #208 (line in Coconut source)


def _show_items(prefix: str, items: _coconut.typing.Iterable[ErrorItem]) -> str:  #214 (line in Coconut source)
    _coconut_where_shown_0 = sorted({showErrorItem(item) for item in items})  #216 (line in Coconut source)


    return f"{prefix} {_or_list(_coconut_where_shown_0)}\n" if _coconut_where_shown_0 else ""  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_items)  #214 (line in Coconut source)


def parseErrorTextPretty(err: ParseError) -> str:  #219 (line in Coconut source)
    """
    parseErrorTextPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error's message, without its position
    """  #223 (line in Coconut source)
    _coconut_case_match_to_4 = err  #224 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #225 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #225 (line in Coconut source)
        _coconut_match_set_name_unexpected = _coconut.unmatched  #225 (line in Coconut source)
        _coconut_match_set_name_expected = _coconut.unmatched  #225 (line in Coconut source)
        unexpected = _coconut.unmatched  #225 (line in Coconut source)
        expected = _coconut.unmatched  #225 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, TrivialError):  #225 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is TrivialError and _coconut.len(_coconut_case_match_to_4) == 3 else _coconut_match_data_fields(_coconut_case_match_to_4, TrivialError, 'TrivialError', 3)  #225 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #225 (line in Coconut source)
            _coconut_match_set_name_unexpected = _coconut_match_temp_37[1]  #225 (line in Coconut source)
            _coconut_match_set_name_expected = _coconut_match_temp_37[2]  #225 (line in Coconut source)
            _coconut_case_match_check_4 = True  #225 (line in Coconut source)
    if _coconut_case_match_check_4:  #225 (line in Coconut source)
        unexpected = _coconut_match_set_name_unexpected  #225 (line in Coconut source)
        expected = _coconut_match_set_name_expected  #225 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #225 (line in Coconut source)
        return (  #226 (line in Coconut source)
            _show_items(  #227 (line in Coconut source)
                "unexpected", (unexpected.x,) if (isinstance)(unexpected, Just) else ())  #228 (line in Coconut source)
            + _show_items("expecting", expected)  #230 (line in Coconut source)
            ) or "unknown parse error\n"  #231 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #232 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #232 (line in Coconut source)
            errors = _coconut.unmatched  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #232 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is FancyError and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, FancyError, 'FancyError', 2)  #232 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_38[1]  #232 (line in Coconut source)
                _coconut_case_match_check_4 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_4:  #232 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #232 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #232 (line in Coconut source)
            return "".join(  #233 (line in Coconut source)
                [line + "\n" for line in map(_show_fancy, sorted(errors, key=_fancy_key))]  #234 (line in Coconut source)
                ) or "unknown fancy parse error\n"  #235 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, TrivialError) or _coconut.isinstance(_coconut_case_match_to_4, FancyError):  #224 (line in Coconut source)
                _coconut.match_already_handled()  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #224 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #224 (line in Coconut source)
            assert not _coconut.isinstance(err, (TrivialError, FancyError))  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorTextPretty)  #219 (line in Coconut source)


def parseErrorPretty(err: ParseError) -> str:  #238 (line in Coconut source)
    """
    parseErrorPretty :: (VisualStream s, ShowErrorComponent e) => ParseError s e -> String
    -- the error with its offset (which is all that's known without the input)
    """  #242 (line in Coconut source)
    return f"offset={err.offset}:\n{parseErrorTextPretty(err)}"  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseErrorPretty)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _error_length(err: ParseError) -> int:  #246 (line in Coconut source)
    _coconut_case_match_to_5 = err  #247 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_5, TrivialError)  #248 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #248 (line in Coconut source)
            _coconut_match_set_name_toks = _coconut.unmatched  #248 (line in Coconut source)
            toks = _coconut.unmatched  #248 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, TrivialError)):  #248 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #248 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #248 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_temp_39[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #248 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #248 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41[0]  #248 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_42, Tokens):  #248 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Tokens and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, Tokens, 'Tokens', 1)  #248 (line in Coconut source)
                            if _coconut_match_temp_43 is not None:  #248 (line in Coconut source)
                                _coconut_match_set_name_toks = _coconut_match_temp_43[0]  #248 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_5:  #248 (line in Coconut source)
            toks = _coconut_match_set_name_toks  #248 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #248 (line in Coconut source)
        return _coconut_tail_call_of(tokensLength)(toks)  #249 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #250 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_5, TrivialError)):  #250 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is TrivialError and _coconut.len(_coconut_case_match_to_5) == 3 else _coconut_match_data_fields(_coconut_case_match_to_5, TrivialError, 'TrivialError', 3)  #250 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #250 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #250 (line in Coconut source)
            return 1  #251 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #252 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #252 (line in Coconut source)
            errors = _coconut.unmatched  #252 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #252 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is FancyError and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, FancyError, 'FancyError', 2)  #252 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #252 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_45[1]  #252 (line in Coconut source)
                _coconut_case_match_check_5 = True  #252 (line in Coconut source)
        if _coconut_case_match_check_5:  #252 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #252 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #252 (line in Coconut source)
            return max(  #253 (line in Coconut source)
                [1,]  #254 (line in Coconut source)
                + [  #255 (line in Coconut source)
                    errorComponentLen(e.error)  #256 (line in Coconut source)
                    for e in errors  #257 (line in Coconut source)
                    if (_coconut.isinstance)(e, ErrorCustom)])  #258 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #247 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, TrivialError) or _coconut.isinstance(_coconut_case_match_to_5, FancyError):  #247 (line in Coconut source)
                _coconut.match_already_handled()  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #247 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #247 (line in Coconut source)
            assert not _coconut.isinstance(err, (TrivialError, FancyError))  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_length)  #246 (line in Coconut source)


def errorBundlePrettyWith(  #263 (line in Coconut source)
    format: _coconut.typing.Callable[[Maybe[str], SourcePos, ParseError], str],  #264 (line in Coconut source)
    bundle: ParseErrorBundle  #265 (line in Coconut source)
    ) -> str:  #266 (line in Coconut source)
    """
    errorBundlePrettyWith :: (Maybe String -> SourcePos -> ParseError s e -> String) -> ParseErrorBundle s e -> String
    -- shows each error with a function of the line it's on, its position,
    --  and the error itself
    """  #271 (line in Coconut source)
    _coconut_where_errors_0 = [bundle.bundleErrors.head, *bundle.bundleErrors.tail]  #275 (line in Coconut source)
    _coconut_where_sources_0 = _moves(map(errorOffset, _coconut_where_errors_0), _source(bundle.bundlePosState))  #276 (line in Coconut source)


    return "".join(  #272 (line in Coconut source)
        _coconut.map(lambda src, err: format(_line_at(src), src.pos, err), _coconut_where_sources_0, _coconut_where_errors_0))  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyWith)  #263 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    def _show_line(line: Maybe[str], pos: SourcePos, length: int) -> str:  #279 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #279 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #279 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(line, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #279 (line in Coconut source)
                pass  #279 (line in Coconut source)
            else:  #279 (line in Coconut source)
                _coconut.match_must_be_total(line)  #279 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #282 (line in Coconut source)
        if _coconut.is_instance(line, _coconut_case_instance_2):  #282 (line in Coconut source)
            return ""  #282 (line in Coconut source)
        if _coconut.isinstance(line, Just):  #283 (line in Coconut source)
            _coconut_case_line_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(line))[0]  #283 (line in Coconut source)
            _coconut_where_number_0 = str(pos.sourceLine)  #286 (line in Coconut source)
            _coconut_where_margin_0 = " " * (len(_coconut_where_number_0) + 1)  #287 (line in Coconut source)
            _coconut_where_before_0 = pos.sourceColumn - 1  #288 (line in Coconut source)
            _coconut_where_width_0 = max(1, min(length, stringLength(_coconut_case_line_0) - _coconut_where_before_0 + 1))  #289 (line in Coconut source)


            return (f"{_coconut_where_margin_0}|\n{_coconut_where_number_0} | {_coconut_case_line_0}\n{_coconut_where_margin_0}| {' ' * _coconut_where_before_0}{'^' * _coconut_where_width_0}\n")  #284 (line in Coconut source)

        raise _coconut.NotImplementedError  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_match_params('1 line, pos, length', {"line": 'Maybe[str]', "pos": 'SourcePos', "length": 'int', "return": 'str'})  #279 (line in Coconut source)
    def _show_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)
        """The line an error is on, with the error underlined."""  #279 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        if not _coconut_match_check_3:  #282 (line in Coconut source)
            if _coconut_match_args_len == 3:  #282 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #282 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_3 = True  #282 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #282 (line in Coconut source)
                        _coconut_match_check_3 = None  #282 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_46, Nothing, 'Nothing', 0, ())  #282 (line in Coconut source)
            if _coconut_match_check_3:  #282 (line in Coconut source)

                return ""  #282 (line in Coconut source)

        if not _coconut_match_check_3:  #283 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("length" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pos")  #283 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("length")  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #283 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_48, Just, 'Just', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                    _coconut_match_set_name_pos = _coconut_match_temp_49  #283 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_50  #283 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_51[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_3 = True  #283 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #283 (line in Coconut source)
                        _coconut_match_check_3 = None  #283 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_48, Just, 'Just', 1, ())  #283 (line in Coconut source)
            if _coconut_match_check_3:  #283 (line in Coconut source)
                line = _coconut_match_set_name_line  #283 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #283 (line in Coconut source)
                length = _coconut_match_set_name_length  #283 (line in Coconut source)

                _coconut_where_number_0 = str(pos.sourceLine)  #286 (line in Coconut source)
                _coconut_where_margin_0 = " " * (len(_coconut_where_number_0) + 1)  #287 (line in Coconut source)
                _coconut_where_before_0 = pos.sourceColumn - 1  #288 (line in Coconut source)
                _coconut_where_width_0 = max(1, min(length, stringLength(line) - _coconut_where_before_0 + 1))  #289 (line in Coconut source)


                return (f"{_coconut_where_margin_0}|\n{_coconut_where_number_0} | {line}\n{_coconut_where_margin_0}| {' ' * _coconut_where_before_0}{'^' * _coconut_where_width_0}\n")  #284 (line in Coconut source)


        if not _coconut_match_check_3:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #279 (line in Coconut source)




def errorBundlePretty(bundle: ParseErrorBundle) -> str:  #292 (line in Coconut source)
    """
    errorBundlePretty :: (VisualStream s, TraversableStream s, ShowErrorComponent e) => ParseErrorBundle s e -> String
    -- every error, with its position and the line it's on
    """  #296 (line in Coconut source)
    return errorBundlePrettyWith(  #297 (line in Coconut source)
        lambda line, pos, err: (  #298 (line in Coconut source)
            f"\n{sourcePosPretty(pos)}:\n{_show_line(line, pos, _error_length(err))}{parseErrorTextPretty(err)}"),  #299 (line in Coconut source)
        bundle  #301 (line in Coconut source)
        )[1:]  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePretty)  #292 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def errorBundlePrettyForGhcPreProcessors(bundle: ParseErrorBundle) -> str:  #305 (line in Coconut source)
    """
    errorBundlePrettyForGhcPreProcessors :: ... => ParseErrorBundle s e -> String
    -- each error as name:line:column:message, as compilers show them
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePrettyWith)(  #310 (line in Coconut source)
        lambda _, pos, err:  #311 (line in Coconut source)
            ((lambda lines: lines[0] if len(lines) == 1 else  #313 (line in Coconut source)
            (lambda message: f"{sourcePosPretty(pos)}:{message}")(  #316 (line in Coconut source)
            "\n".join(  #313 (line in Coconut source)
                [" " + line for line in lines])))(  #314 (line in Coconut source)
            parseErrorTextPretty(err).splitlines())),  #312 (line in Coconut source)
        bundle)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorBundlePrettyForGhcPreProcessors)  #305 (line in Coconut source)


def attachSourcePos(  #322 (line in Coconut source)
    offset: _coconut.typing.Callable[[T.Any], int],  #323 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #324 (line in Coconut source)
    pst: PosState) -> (  #325 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[T.Any, SourcePos])], PosState]):  #326 (line in Coconut source)
    """
    attachSourcePos :: (Traversable t, TraversableStream s) => (a -> Int) -> t a -> PosState s -> (t (a, SourcePos), PosState s)
    -- pairs each item with the position of its offset (the items must be in
    --  the order of their offsets)
    """  #331 (line in Coconut source)
    _coconut_where_items_0 = list(xs)  #333 (line in Coconut source)
    _coconut_where_start_0 = _source(pst)  #334 (line in Coconut source)
    _coconut_where_sources_1 = _moves(map(offset, _coconut_where_items_0), _coconut_where_start_0)  #335 (line in Coconut source)


    return (list(zip(_coconut_where_items_0, map(((lambda _coconut_obj: _coconut_obj.pos) if TYPE_CHECKING else _coconut.operator.attrgetter("pos")), _coconut_where_sources_1))), _pos_state(([_coconut_where_start_0,] + _coconut_where_sources_1)[-1]))  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(attachSourcePos)  #322 (line in Coconut source)


__all__ = [  #338 (line in Coconut source)
    "Tokens",  #339 (line in Coconut source)
    "Label",  #340 (line in Coconut source)
    "EndOfInput",  #341 (line in Coconut source)
    "ErrorFail",  #342 (line in Coconut source)
    "ErrorIndentation",  #343 (line in Coconut source)
    "ErrorCustom",  #344 (line in Coconut source)
    "TrivialError",  #345 (line in Coconut source)
    "FancyError",  #346 (line in Coconut source)
    "ErrorItem",  #347 (line in Coconut source)
    "ErrorFancy",  #348 (line in Coconut source)
    "ParseError",  #349 (line in Coconut source)
    "ParseErrorBundle",  #350 (line in Coconut source)
    "mapParseError",  #351 (line in Coconut source)
    "errorOffset",  #352 (line in Coconut source)
    "setErrorOffset",  #353 (line in Coconut source)
    "mergeError",  #354 (line in Coconut source)
    "showErrorComponent",  #355 (line in Coconut source)
    "errorComponentLen",  #356 (line in Coconut source)
    "showErrorItem",  #357 (line in Coconut source)
    "parseErrorTextPretty",  #358 (line in Coconut source)
    "parseErrorPretty",  #359 (line in Coconut source)
    "errorBundlePrettyWith",  #360 (line in Coconut source)
    "errorBundlePretty",  #361 (line in Coconut source)
    "errorBundlePrettyForGhcPreProcessors",  #362 (line in Coconut source)
    "attachSourcePos"]  #363 (line in Coconut source)
