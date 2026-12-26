#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ba21a37

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Options/Applicative/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative: command-line parsers built with Applicative and
Alternative (the optparse-applicative package):

    data Opts(name: str, count: int, verbose: bool)

    opts = liftA3(
        Opts,
        strOption(long("name") <> short("n") <> metavar("NAME") <> help("Who to greet")),
        option(auto, long("count") <> value(1) <> showDefault <> help("How many times")),
        switch(long("verbose") <> short("v")),
    )
    main = execParser(info(opts <**> helper, fullDesc <> progDesc("Greet someone")))

A Parser is a tree of options combined with <*>, <|>, many, some, and
optional. Running it takes the arguments one at a time: each option or
positional argument fills in the first leaf of the tree that accepts it,
and at the end the tree is evaluated, with defaults (value(...)) for the
leaves that weren't given. The same tree gives the usage line, the
--help text, and the "Missing:" error.

Readers (ReadM) turn an argument into a value: str_ (Haskell's str) keeps
it as a string, auto reads it as a Haskell literal (with the prelude's
read, so a number is just 3 but a string needs quotes), and eitherReader
or maybeReader wrap a function. Modifiers (Mod) combine with <>: long,
short, metavar, help, value, showDefault, hidden, internal, and command
(for subparser); info takes progDesc, header, footer, and failureCode, and
prefs takes showHelpOnError, showHelpOnEmpty, disambiguate, columns, and
others.

The help text is a Prettyprinter Doc that's wrapped to fit the terminal's
columns: helpDoc, headerDoc, footerDoc, and progDescDoc take one, with any
of the styles in Options.Applicative.Help. Programs can also complete
their arguments in a shell, with completeWith, action, and completer
(see Options.Applicative.BashCompletion).

Haskell's flag' is flag_, and str is str_.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import prelude.Options.Applicative.Builder as _Builder  #40 (line in Coconut source)
import prelude.Options.Applicative.Extra as _Extra  #41 (line in Coconut source)
from prelude.Control.Applicative import many  # NOQA (re-exported, as Options.Applicative does)  #42 (line in Coconut source)
from prelude.Control.Applicative import some  # NOQA (re-exported, as Options.Applicative does)  #42 (line in Coconut source)
from prelude.Control.Applicative import optional  # NOQA (re-exported, as Options.Applicative does)  #42 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Options.Applicative.Builder")  # type: ignore  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Options.Applicative.Builder import *  # type: ignore  # NOQA (re-exported)  #43 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #43 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Options.Applicative.Extra")  # type: ignore  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Options.Applicative.Extra import *  # type: ignore  # NOQA (re-exported)  #44 (line in Coconut source)
_coconut_star_import_1.finish()  # type: ignore  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Options.Applicative.Types import ParseError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ErrorMsg  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import InfoMsg  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ShowHelpText  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import UnknownError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import MissingError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ExpectsArgError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import UnexpectedError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ReadM  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAsk  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import Completer  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import mkCompleter  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserHelp  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserFailure  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import CompletionResult  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserResult  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import Success  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import CompletionInvoked  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Options.Applicative.Types import overFailure  # NOQA (re-exported)  #45 (line in Coconut source)


__all__ = [  #73 (line in Coconut source)
    "ParseError",  #74 (line in Coconut source)
    "ErrorMsg",  #75 (line in Coconut source)
    "InfoMsg",  #76 (line in Coconut source)
    "ShowHelpText",  #77 (line in Coconut source)
    "UnknownError",  #78 (line in Coconut source)
    "MissingError",  #79 (line in Coconut source)
    "ExpectsArgError",  #80 (line in Coconut source)
    "UnexpectedError",  #81 (line in Coconut source)
    "ReadM",  #82 (line in Coconut source)
    "readerAsk",  #83 (line in Coconut source)
    "Completer",  #84 (line in Coconut source)
    "mkCompleter",  #85 (line in Coconut source)
    "Option",  #86 (line in Coconut source)
    "Parser",  #87 (line in Coconut source)
    "ParserInfo",  #88 (line in Coconut source)
    "ParserPrefs",  #89 (line in Coconut source)
    "ParserHelp",  #90 (line in Coconut source)
    "ParserFailure",  #91 (line in Coconut source)
    "CompletionResult",  #92 (line in Coconut source)
    "ParserResult",  #93 (line in Coconut source)
    "Success",  #94 (line in Coconut source)
    "Failure",  #95 (line in Coconut source)
    "CompletionInvoked",  #96 (line in Coconut source)
    "overFailure",  #97 (line in Coconut source)
    "many",  #98 (line in Coconut source)
    "some",  #99 (line in Coconut source)
    "optional"]  #100 (line in Coconut source)
__all__.extend(_Builder.__all__)  # NOQA (re-exported; pyright reads this form)  #102 (line in Coconut source)
__all__.extend(_Extra.__all__)  # NOQA (re-exported; pyright reads this form)  #103 (line in Coconut source)
