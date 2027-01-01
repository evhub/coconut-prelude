#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb01d851

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Regex/TDFA.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Regex.TDFA (the regex-tdfa package): POSIX extended regular expressions.

    from prelude.Text.Regex.TDFA import operator =~
    from prelude.Text.Regex.TDFA import getAllTextMatches

    if email =~ "^[^@ ]+@[^@ ]+$": ...
    getAllTextMatches("rgb(12, 0, 255)" =~ "[0-9]+") == ["12", "0", "255"]

They match the longest string that they can, starting as far left as they can,
so "ab" =~ "a|ab" matches "ab", where Text.Regex.PCRE and Python's re would
match "a". Besides what POSIX has, such as [[:alpha:]], there are \\d, \\w, and
\\s, their opposites \\D, \\W, and \\S, and \\b, \\B, \\<, and \\> for the edges of
words. See Text.Regex.Base for what to do with a match.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

import prelude.Text.Regex.Base as _Base  #19 (line in Coconut source)
from prelude.base.classes import fail  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Regex.Base")  # type: ignore  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Text.Regex.Base import *  # type: ignore  # NOQA (re-exported)  #22 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Text.Regex.Base import _operators  #23 (line in Coconut source)
from prelude.Text.Regex.Internal import Options  #24 (line in Coconut source)
from prelude.Text.Regex.Internal import Program  #24 (line in Coconut source)
from prelude.Text.Regex.Internal import compileRegex  #24 (line in Coconut source)
from prelude.Text.Regex.Internal import matchesOf  #24 (line in Coconut source)




class CompOption(_coconut.NamedTuple("CompOption", [("caseSensitive", 'bool'), ("multiline", 'bool'), ("extended", 'bool')])):  #31 (line in Coconut source)
    """
    data CompOption = CompOption {caseSensitive :: Bool, multiline :: Bool, ...}
    -- with multiline, ^ and $ match at each line, and . and [^...] don't match
    --  newlines. (extended is not Haskell's: without it, ( ) { } | + and ? are
    --  ordinary characters unless there's a backslash before them)
    """  #41 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('caseSensitive', 'multiline', 'extended')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        caseSensitive: bool  #31 (line in Coconut source)
        multiline: bool  #31 (line in Coconut source)
        extended: bool  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (caseSensitive, multiline, extended,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls,  #31 (line in Coconut source)
        caseSensitive: bool=True,  #32 (line in Coconut source)
        multiline: bool=True,  #33 (line in Coconut source)
        extended: bool=True):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (caseSensitive, multiline, extended))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #31 (line in Coconut source)
        _field_defaults = {"caseSensitive": __new__.__defaults__[0], "multiline": __new__.__defaults__[1], "extended": __new__.__defaults__[2]}  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('caseSensitive', 'multiline', 'extended'))  #31 (line in Coconut source)

class ExecOption(_coconut.NamedTuple("ExecOption", [("captureGroups", 'bool')])):  #44 (line in Coconut source)
    """
    data ExecOption = ExecOption {captureGroups :: Bool}
    -- without captureGroups, a match doesn't say where its groups are
    """  #48 (line in Coconut source)


    #: defaultCompOpt :: CompOption
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('captureGroups',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        captureGroups: bool  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captureGroups,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls, captureGroups: bool=True):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (captureGroups,))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #44 (line in Coconut source)
        _field_defaults = {"captureGroups": __new__.__defaults__[0]}  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captureGroups',))  #44 (line in Coconut source)

defaultCompOpt = CompOption()  #52 (line in Coconut source)
#: blankCompOpt :: CompOption
blankCompOpt = CompOption(multiline=False)  #54 (line in Coconut source)
#: defaultExecOpt :: ExecOption
defaultExecOpt = ExecOption()  #56 (line in Coconut source)
#: blankExecOpt :: ExecOption
blankExecOpt = defaultExecOpt  #58 (line in Coconut source)


class Regex(_coconut.NamedTuple("Regex", [("program", 'Program'), ("comp", 'CompOption'), ("exec_", 'ExecOption'), ("source", '_coconut.typing.Union[str, bytes]')])):  #61 (line in Coconut source)
    """
    data Regex
    -- a compiled regular expression, which makeRegex makes
    """  #65 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('program', 'comp', 'exec_', 'source')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        program: Program  #61 (line in Coconut source)
        comp: CompOption  #61 (line in Coconut source)
        exec_: ExecOption  #61 (line in Coconut source)
        source: _coconut.typing.Union[str, bytes]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program, comp, exec_, source,) = _coconut.data_field_getters(4)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __spans__(self, source: T.Any) -> _coconut.typing.Iterable[T.Any]:  #67 (line in Coconut source)
        some = None if self.exec_.captureGroups else 1  #68 (line in Coconut source)
        return _coconut_tail_call_of(map)(_coconut.operator.itemgetter((_coconut.slice(None, some))), matchesOf(self.program, _chars(source)))  #69 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return (isinstance)(other, Regex) and (self.source, self.comp, self.exec_) == (  #72 (line in Coconut source)
            other.source, other.comp, other.exec_)  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __hash__(self) -> int:  #76 (line in Coconut source)
        return _coconut_tail_call_of(hash)((self.source, self.comp, self.exec_))  #76 (line in Coconut source)


    def __repr__(self) -> str:  #78 (line in Coconut source)
        return f"<Regex {self.source!r}>"  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program', 'comp', 'exec_', 'source'))  #78 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def _chars(source: _coconut.typing.Union[str, bytes]) -> str:  #81 (line in Coconut source)
    """A str with one character for each one of source, or each byte."""  #82 (line in Coconut source)
    if (isinstance)(source, bytes):  #83 (line in Coconut source)
        return _coconut_tail_call_of(source.decode)("latin-1")  #83 (line in Coconut source)
    return source  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chars)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def compile_(  #86 (line in Coconut source)
    comp: CompOption,  #87 (line in Coconut source)
    exec_: ExecOption,  #88 (line in Coconut source)
    source: _coconut.typing.Union[str, bytes]  #89 (line in Coconut source)
    ) -> Either[str, Regex]:  #90 (line in Coconut source)
    """
    compile :: CompOption -> ExecOption -> String -> Either String Regex
    -- (from Text.Regex.TDFA.String) or what's wrong with the regular expression
    """  #94 (line in Coconut source)
    _coconut_case_match_to_0 = compileRegex(  #95 (line in Coconut source)
        Options(comp.extended, comp.caseSensitive, comp.multiline), _chars(source))  #96 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #98 (line in Coconut source)
        message = _coconut.unmatched  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        message = _coconut_match_set_name_message  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return _coconut_tail_call_of(Left)(message)  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
            _coconut_match_set_name_program = _coconut.unmatched  #99 (line in Coconut source)
            program = _coconut.unmatched  #99 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #99 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0:  #99 (line in Coconut source)
            program = _coconut_match_set_name_program  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Regex(program, comp, exec_, source))  #99 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #95 (line in Coconut source)
                _coconut.match_already_handled()  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #95 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #95 (line in Coconut source)

    raise _coconut_MatchError('match compileRegex(Options(comp.extended, comp.caseSensitive, comp.multiline), _chars(source)):', _coconut_case_match_to_0)  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(compile_)  #86 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def makeRegex(source: _coconut.typing.Union[str, bytes]) -> Regex:  #102 (line in Coconut source)
    """
    makeRegex :: RegexMaker regex compOpt execOpt source => source -> regex
    -- an error if it's not a regular expression
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(makeRegexOpts)(defaultCompOpt, defaultExecOpt, source)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegex)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def makeRegexOpts(comp: CompOption, exec_: ExecOption, source: _coconut.typing.Union[str, bytes]) -> Regex:  #110 (line in Coconut source)
    """
    makeRegexOpts :: RegexMaker regex compOpt execOpt source => compOpt -> execOpt -> source -> regex
    """  #113 (line in Coconut source)
    _coconut_case_match_to_1 = compile_(comp, exec_, source)  #114 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #115 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #115 (line in Coconut source)
        message = _coconut.unmatched  #115 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #115 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #115 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_2[0]  #115 (line in Coconut source)
            _coconut_case_match_check_1 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_1:  #115 (line in Coconut source)
        message = _coconut_match_set_name_message  #115 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #115 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #115 (line in Coconut source)
            f"Text.Regex: {source!r} isn't a regular expression:\n{message}")  #116 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #118 (line in Coconut source)
            _coconut_match_set_name_regex = _coconut.unmatched  #118 (line in Coconut source)
            regex = _coconut.unmatched  #118 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #118 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #118 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_3[0]  #118 (line in Coconut source)
                _coconut_case_match_check_1 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_1:  #118 (line in Coconut source)
            regex = _coconut_match_set_name_regex  #118 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #118 (line in Coconut source)
            return regex  #118 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #114 (line in Coconut source)
                _coconut.match_already_handled()  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #114 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #114 (line in Coconut source)

    raise _coconut_MatchError('match compile_(comp, exec_, source):', _coconut_case_match_to_1)  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexOpts)  #110 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def makeRegexM(source: _coconut.typing.Union[str, bytes]) -> T.Any:  #121 (line in Coconut source)
    """
    makeRegexM :: (RegexMaker regex compOpt execOpt source, MonadFail m) => source -> m regex
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(makeRegexOptsM)(defaultCompOpt, defaultExecOpt, source)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexM)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def makeRegexOptsM(comp: CompOption, exec_: ExecOption, source: _coconut.typing.Union[str, bytes]) -> T.Any:  #128 (line in Coconut source)
    """
    makeRegexOptsM :: (RegexMaker regex compOpt execOpt source, MonadFail m)
                   => compOpt -> execOpt -> source -> m regex
    """  #132 (line in Coconut source)
    _coconut_case_match_to_2 = compile_(comp, exec_, source)  #133 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #134 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #134 (line in Coconut source)
        message = _coconut.unmatched  #134 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #134 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_4[0]  #134 (line in Coconut source)
            _coconut_case_match_check_2 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_2:  #134 (line in Coconut source)
        message = _coconut_match_set_name_message  #134 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #134 (line in Coconut source)
        return _coconut_tail_call_of(fail)(message)  #134 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #135 (line in Coconut source)
            _coconut_match_set_name_regex = _coconut.unmatched  #135 (line in Coconut source)
            regex = _coconut.unmatched  #135 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #135 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_5[0]  #135 (line in Coconut source)
                _coconut_case_match_check_2 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_2:  #135 (line in Coconut source)
            regex = _coconut_match_set_name_regex  #135 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #135 (line in Coconut source)
            return _coconut_tail_call_of(pure)(regex)  #135 (line in Coconut source)


    #: (=~) :: source -> source1 -> target
    #: -- the first match of a regular expression in a string: see Text.Regex.Base
    #: (=~~) :: MonadFail m => source -> source1 -> m target
    #: -- the same, but it fails if there's no match
    if _coconut_case_match_check_2 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #133 (line in Coconut source)
                _coconut.match_already_handled()  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #133 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #133 (line in Coconut source)

    raise _coconut_MatchError('match compile_(comp, exec_, source):', _coconut_case_match_to_2)  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexOptsM)  #128 (line in Coconut source)


_coconut_op_U3d_U7e, _coconut_op_U3d_U7e_U7e = _operators(makeRegex)  #142 (line in Coconut source)


__all__ = ["_coconut_op_U3d_U7e", "_coconut_op_U3d_U7e_U7e",  #145 (line in Coconut source)
    "CompOption",  #148 (line in Coconut source)
    "ExecOption",  #149 (line in Coconut source)
    "defaultCompOpt",  #150 (line in Coconut source)
    "blankCompOpt",  #151 (line in Coconut source)
    "defaultExecOpt",  #152 (line in Coconut source)
    "blankExecOpt",  #153 (line in Coconut source)
    "Regex",  #154 (line in Coconut source)
    "compile_",  #155 (line in Coconut source)
    "makeRegex",  #156 (line in Coconut source)
    "makeRegexOpts",  #157 (line in Coconut source)
    "makeRegexM",  #158 (line in Coconut source)
    "makeRegexOptsM"]  #159 (line in Coconut source)
__all__.extend(_Base.__all__)  # NOQA (re-exported; pyright reads this form)  #161 (line in Coconut source)
