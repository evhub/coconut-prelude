#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc78b3c1d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Regex/PCRE.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Regex.PCRE (the regex-pcre package): regular expressions like Perl's,
which are Python's own here, with everything that the re module supports, such
as lookahead, backreferences, and .*?

    from prelude.Text.Regex.PCRE import operator =~

    ("<b>one</b> <b>two</b>" =~ "<b>(.*?)</b>").mrSubList == ["one"]

See Text.Regex.Base for what to do with a match, and Text.Regex.TDFA for
regular expressions that always match as much as they can, as POSIX says.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

import prelude.Text.Regex.Base as _Base  #17 (line in Coconut source)
from prelude.base.classes import fail  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Regex.Base")  # type: ignore  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Text.Regex.Base import *  # type: ignore  # NOQA (re-exported)  #19 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Text.Regex.Base import _operators  #20 (line in Coconut source)




if TYPE_CHECKING:  #27 (line in Coconut source)
    CompOption = _coconut.TypeAliasType("CompOption", 'int')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    CompOption = _coconut_type_alias('CompOption', 'int', _coconut.globals())  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    ExecOption = _coconut.TypeAliasType("ExecOption", 'int')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ExecOption = _coconut_type_alias('ExecOption', 'int', _coconut.globals())  #28 (line in Coconut source)


#: compBlank :: CompOption
compBlank = 0  #31 (line in Coconut source)
#: compCaseless :: CompOption
compCaseless = int(re.IGNORECASE)  #33 (line in Coconut source)
#: compDotAll :: CompOption
#: -- . matches newlines too
compDotAll = int(re.DOTALL)  #36 (line in Coconut source)
#: compExtended :: CompOption
#: -- spaces in the regular expression are ignored, and # starts a comment
compExtended = int(re.VERBOSE)  #39 (line in Coconut source)
#: compMultiline :: CompOption
#: -- ^ and $ match at each line
compMultiline = int(re.MULTILINE)  #42 (line in Coconut source)
#: defaultCompOpt :: CompOption
defaultCompOpt = compMultiline  #44 (line in Coconut source)

#: execBlank :: ExecOption
execBlank = 0  #47 (line in Coconut source)
#: defaultExecOpt :: ExecOption
defaultExecOpt = execBlank  #49 (line in Coconut source)


class Regex(_coconut.NamedTuple("Regex", [("pattern", 're.Pattern[T.Any]')])):  #52 (line in Coconut source)
    """
    data Regex
    -- a compiled regular expression, which is one of Python's
    """  #56 (line in Coconut source)

    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('pattern',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        pattern: re.Pattern[T.Any]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __spans__(self, source: T.Any) -> _coconut.typing.Iterable[T.Any]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(map)(  #58 (line in Coconut source)
            _spans, self.pattern.finditer(source))  #59 (line in Coconut source)


    def __repr__(self) -> str:  #62 (line in Coconut source)
        return f"<Regex {self.pattern.pattern!r}>"  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #62 (line in Coconut source)

def _spans(m: re.Match[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #65 (line in Coconut source)
    return [None if m.start(i) < 0 else m.span(i) for i in range(m.re.groups + 1)]  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spans)  #65 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def makeRegex(source: _coconut.typing.Union[str, bytes]) -> Regex:  #69 (line in Coconut source)
    """
    makeRegex :: RegexMaker regex compOpt execOpt source => source -> regex
    -- raises re.error if it's not a regular expression
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(makeRegexOpts)(defaultCompOpt, defaultExecOpt, source)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegex)  #69 (line in Coconut source)


def makeRegexOpts(comp: CompOption, exec_: ExecOption, source: _coconut.typing.Union[str, bytes]) -> Regex:  #77 (line in Coconut source)
    """
    makeRegexOpts :: RegexMaker regex compOpt execOpt source => compOpt -> execOpt -> source -> regex
    """  #80 (line in Coconut source)
    return Regex(re.compile(source, comp))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexOpts)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def makeRegexM(source: _coconut.typing.Union[str, bytes]) -> T.Any:  #84 (line in Coconut source)
    """
    makeRegexM :: (RegexMaker regex compOpt execOpt source, MonadFail m) => source -> m regex
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(makeRegexOptsM)(defaultCompOpt, defaultExecOpt, source)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexM)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def makeRegexOptsM(comp: CompOption, exec_: ExecOption, source: _coconut.typing.Union[str, bytes]) -> T.Any:  #91 (line in Coconut source)
    """
    makeRegexOptsM :: (RegexMaker regex compOpt execOpt source, MonadFail m)
                   => compOpt -> execOpt -> source -> m regex
    """  #95 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call(makeRegexOpts, comp, exec_, source)  #96 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Expected if TYPE_CHECKING or _coconut_type(Expected) is _coconut_type else _coconut_checkable(Expected))  #97 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #97 (line in Coconut source)
            _coconut_match_set_name_regex = _coconut.unmatched  #97 (line in Coconut source)
            regex = _coconut.unmatched  #97 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected if TYPE_CHECKING or _coconut_type(Expected) is _coconut_type else _coconut_checkable(Expected))):  #97 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_0[0]  #97 (line in Coconut source)
                _coconut_case_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_0:  #97 (line in Coconut source)
            regex = _coconut_match_set_name_regex  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
        return _coconut_tail_call_of(pure)(regex)  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #98 (line in Coconut source)
                err = _coconut.unmatched  #98 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected if TYPE_CHECKING or _coconut_type(Expected) is _coconut_type else _coconut_checkable(Expected))):  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 0, ('error',))  # type: _coconut_matched_fields  #98 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #98 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut.getattr(_coconut_case_match_to_0, 'error', _coconut_sentinel)  #98 (line in Coconut source)
                    if _coconut_match_temp_2 is not _coconut_sentinel:  #98 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_2  #98 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_case_match_check_0:  #98 (line in Coconut source)
                err = _coconut_match_set_name_err  #98 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            return _coconut_tail_call_of(fail)(str(err))  #98 (line in Coconut source)


    #: (=~) :: source -> source1 -> target
    #: -- the first match of a regular expression in a string: see Text.Regex.Base
    #: (=~~) :: MonadFail m => source -> source1 -> m target
    #: -- the same, but it fails if there's no match
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #96 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Expected)(_coconut_case_match_to_0))[1]  #96 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Expected)(_coconut_case_match_to_0))[0]  #96 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is None:  #96 (line in Coconut source)
                    _coconut.match_already_handled()  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #96 (line in Coconut source)
                    _coconut.match_already_handled()  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #96 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #96 (line in Coconut source)

    raise _coconut_MatchError('match safe_call(makeRegexOpts, comp, exec_, source):', _coconut_case_match_to_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRegexOptsM)  #91 (line in Coconut source)


_coconut_op_U3d_U7e, _coconut_op_U3d_U7e_U7e = _operators(makeRegex)  #105 (line in Coconut source)


__all__ = ["_coconut_op_U3d_U7e", "_coconut_op_U3d_U7e_U7e",  #108 (line in Coconut source)
    "Regex",  #111 (line in Coconut source)
    "CompOption",  #112 (line in Coconut source)
    "ExecOption",  #113 (line in Coconut source)
    "compBlank",  #114 (line in Coconut source)
    "compCaseless",  #115 (line in Coconut source)
    "compDotAll",  #116 (line in Coconut source)
    "compExtended",  #117 (line in Coconut source)
    "compMultiline",  #118 (line in Coconut source)
    "defaultCompOpt",  #119 (line in Coconut source)
    "execBlank",  #120 (line in Coconut source)
    "defaultExecOpt",  #121 (line in Coconut source)
    "makeRegex",  #122 (line in Coconut source)
    "makeRegexM",  #123 (line in Coconut source)
    "makeRegexOpts",  #124 (line in Coconut source)
    "makeRegexOptsM"]  #125 (line in Coconut source)
__all__.extend(_Base.__all__)  # NOQA (re-exported; pyright reads this form)  #127 (line in Coconut source)
